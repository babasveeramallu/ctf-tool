import hashlib
from pathlib import Path

hashes = {
    '6caf35a09c1ee2ff411eb26622ecfe1a',
    '2e68aa900ff2038f328bc5bc93aeaae0',
    'cc7d10182248de6a9555269251afb8ca',
}

wordlists = [Path('rockyou_full.txt'), Path('rockyou_2025_05.txt')]
wordlist = None
for w in wordlists:
    if w.exists():
        wordlist = w
        break

if not wordlist:
    print('No wordlist found')
    raise SystemExit(1)

print(f'Using wordlist: {wordlist}')
found_md5 = {}
found_ntlm = {}
count = 0

with wordlist.open('r', encoding='utf-8', errors='ignore') as f:
    for line in f:
        pw = line.rstrip('\n\r')
        if not pw:
            continue
        count += 1

        pw_bytes = pw.encode('utf-8', errors='ignore')
        md5 = hashlib.md5(pw_bytes).hexdigest()
        if md5 in hashes and md5 not in found_md5:
            found_md5[md5] = pw

        # NTLM = MD4(UTF-16LE(password))
        try:
            ntlm = hashlib.new('md4', pw.encode('utf-16le')).hexdigest()
        except ValueError:
            ntlm = None
        if ntlm in hashes and ntlm not in found_ntlm:
            found_ntlm[ntlm] = pw

        if count % 2000000 == 0:
            print(f'Checked {count:,} passwords | MD5 hits: {len(found_md5)} | NTLM hits: {len(found_ntlm)}')

print('\nRESULTS')
for h in sorted(hashes):
    print(h)
    print(f'  MD5 : {found_md5.get(h)}')
    print(f'  NTLM: {found_ntlm.get(h)}')
