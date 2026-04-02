from __future__ import annotations

import hashlib
import urllib.request
from pathlib import Path
from typing import Iterable

from Crypto.Cipher import DES
from Crypto.Hash import MD4

HASH_FILE = Path("hashes_pairs.txt")
LIST_DIR = Path("wordlists_nonrockyou")
LIST_DIR.mkdir(exist_ok=True)

LIST_URLS = [
    (
        "seclists_darkc0de.txt",
        "https://raw.githubusercontent.com/danielmiessler/SecLists/master/Passwords/darkc0de.txt",
    ),
    (
        "seclists_openwall_all.txt",
        "https://raw.githubusercontent.com/danielmiessler/SecLists/master/Passwords/openwall.net-all.txt",
    ),
    (
        "seclists_corporate.txt",
        "https://raw.githubusercontent.com/danielmiessler/SecLists/master/Passwords/corporate_passwords.txt",
    ),
    (
        "seclists_stupid_prod.txt",
        "https://raw.githubusercontent.com/danielmiessler/SecLists/master/Passwords/stupid-ones-in-production.txt",
    ),
]


def ensure_lists() -> list[Path]:
    out = []
    for name, url in LIST_URLS:
        path = LIST_DIR / name
        if not path.exists():
            print(f"Downloading {name} ...")
            urllib.request.urlretrieve(url, path)
        out.append(path)
    return out


def set_odd_parity(byte_val: int) -> int:
    # Ensure each DES key byte has odd parity.
    parity = 0
    for i in range(7):
        parity ^= (byte_val >> i) & 1
    if parity == 0:
        return byte_val | 1
    return byte_val & 0xFE


def lm_des_key(key7: bytes) -> bytes:
    k = [0] * 8
    k[0] = key7[0] & 0xFE
    k[1] = ((key7[0] << 7) | (key7[1] >> 1)) & 0xFE
    k[2] = ((key7[1] << 6) | (key7[2] >> 2)) & 0xFE
    k[3] = ((key7[2] << 5) | (key7[3] >> 3)) & 0xFE
    k[4] = ((key7[3] << 4) | (key7[4] >> 4)) & 0xFE
    k[5] = ((key7[4] << 3) | (key7[5] >> 5)) & 0xFE
    k[6] = ((key7[5] << 2) | (key7[6] >> 6)) & 0xFE
    k[7] = (key7[6] << 1) & 0xFE
    return bytes(set_odd_parity(x) for x in k)


def lm_hash(password: str) -> str | None:
    try:
        pw = password.upper().encode("ascii", errors="ignore")
    except Exception:
        return None
    pw14 = (pw + b"\x00" * 14)[:14]
    part1 = pw14[:7]
    part2 = pw14[7:14]

    key1 = lm_des_key(part1)
    key2 = lm_des_key(part2)
    magic = b"KGS!@#$%"

    h1 = DES.new(key1, DES.MODE_ECB).encrypt(magic)
    h2 = DES.new(key2, DES.MODE_ECB).encrypt(magic)
    return (h1 + h2).hex()


def ntlm_hash(password: str) -> str:
    h = MD4.new()
    h.update(password.encode("utf-16le", errors="ignore"))
    return h.hexdigest()


def md5_hash(password: str) -> str:
    return hashlib.md5(password.encode("utf-8", errors="ignore")).hexdigest()


def load_pairs(path: Path) -> list[tuple[str, str]]:
    pairs = []
    for raw in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw.strip()
        if not line or ":" not in line:
            continue
        left, right = line.split(":", 1)
        pairs.append((left.lower(), right.lower()))
    return pairs


def iter_candidates(files: Iterable[Path]):
    seen = set()

    # Some generated candidates beyond list files.
    for base in ["password", "welcome", "admin", "letmein", "qwerty", "winter", "summer", "spring", "fall"]:
        for y in range(2018, 2031):
            cand = f"{base}{y}"
            if cand not in seen:
                seen.add(cand)
                yield cand
            cand2 = f"{base.capitalize()}{y}!"
            if cand2 not in seen:
                seen.add(cand2)
                yield cand2

    for fp in files:
        print(f"Scanning {fp.name} ...")
        with fp.open("r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                pw = line.rstrip("\n\r")
                if not pw or pw in seen:
                    continue
                seen.add(pw)
                yield pw


def main() -> None:
    if not HASH_FILE.exists():
        print("Missing hashes_pairs.txt")
        return

    pairs = load_pairs(HASH_FILE)
    if not pairs:
        print("No hash pairs found in hashes_pairs.txt")
        return

    files = ensure_lists()

    left_targets = {l for l, _ in pairs}
    right_targets = {r for _, r in pairs}

    found_left_lm: dict[str, str] = {}
    found_right_ntlm: dict[str, str] = {}
    found_right_md5: dict[str, str] = {}

    checked = 0
    for pw in iter_candidates(files):
        checked += 1
        if checked % 200000 == 0:
            print(
                f"Checked {checked:,} | LM:{len(found_left_lm)} NTLM:{len(found_right_ntlm)} MD5:{len(found_right_md5)}"
            )

        lmh = lm_hash(pw)
        if lmh and lmh in left_targets and lmh not in found_left_lm:
            found_left_lm[lmh] = pw

        nth = ntlm_hash(pw)
        if nth in right_targets and nth not in found_right_ntlm:
            found_right_ntlm[nth] = pw

        md5h = md5_hash(pw)
        if md5h in right_targets and md5h not in found_right_md5:
            found_right_md5[md5h] = pw

    print("\n==== RESULTS ====")
    print(f"Candidates checked: {checked:,}")
    for i, (left, right) in enumerate(pairs, start=1):
        print(f"\nPair {i}")
        print(f"  LEFT  {left}  | LM    -> {found_left_lm.get(left)}")
        print(f"  RIGHT {right} | NTLM  -> {found_right_ntlm.get(right)}")
        print(f"  RIGHT {right} | MD5   -> {found_right_md5.get(right)}")


if __name__ == "__main__":
    main()
