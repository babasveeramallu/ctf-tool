#!/usr/bin/env python3
"""Test password cracking with full rockyou wordlist"""

import binascii
import hashlib
import time
from Crypto.Cipher import AES

def crack_with_full_wordlist(ciphertext_hex: str, wordlist_path: str, label: str = ""):
    """Crack using MD5-based AES decryption (fastest approach)"""
    ciphertext = binascii.unhexlify(ciphertext_hex)
    
    print(f"\n{'='*80}")
    print(f"{label}: {ciphertext_hex}")
    print(f"{'='*80}")
    
    start = time.perf_counter()
    candidates = []
    
    try:
        with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
            for i, line in enumerate(f):
                if i % 100000 == 0 and i > 0:
                    elapsed = time.perf_counter() - start
                    rate = i / elapsed
                    print(f"  Tried {i:,} passwords ({rate:.0f}/sec)...")
                
                password = line.strip()
                if not password:
                    continue
                
                # MD5-based key derivation (fastest)
                key = hashlib.md5(password.encode('utf-8', errors='ignore')).digest()
                cipher = AES.new(key, AES.MODE_ECB)
                plaintext = cipher.decrypt(ciphertext)
                
                # Count ASCII printable chars
                ascii_count = sum(1 for b in plaintext if 32 <= b <= 126)
                
                # Collect candidates with >10 ASCII chars
                if ascii_count >= 10:
                    candidates.append({
                        'password': password,
                        'plaintext_hex': plaintext.hex(),
                        'plaintext_repr': repr(plaintext),
                        'ascii_chars': ''.join(chr(b) for b in plaintext if 32 <= b <= 126),
                        'ascii_count': ascii_count
                    })
    
    except Exception as e:
        print(f"ERROR: {e}")
        return
    
    # Sort by ASCII count (highest first)
    candidates.sort(key=lambda x: x['ascii_count'], reverse=True)
    
    elapsed = time.perf_counter() - start
    print(f"\nCracking completed in {elapsed:.1f}s")
    print(f"Total candidates with >10 ASCII: {len(candidates)}")
    
    if candidates:
        print("\nTop 20 candidates:\n")
        for j, cand in enumerate(candidates[:20]):
            print(f"{j+1}. Password: {cand['password']}")
            print(f"   ASCII count: {cand['ascii_count']}/16")
            print(f"   ASCII chars: '{cand['ascii_chars']}'")
            print(f"   Plaintext: {cand['plaintext_repr']}")
            print()

# Test all three
test_cases = [
    ("6caf35a09c1ee2ff411eb26622ecfe1a", "Test 1"),
    ("2e68aa900ff2038f328bc5bc93aeaae0", "Test 2"),
    ("cc7d10182248de6a9555269251afb8ca", "Test 3"),
]

wordlist = "rockyou_full.txt"

for ciphertext, label in test_cases:
    crack_with_full_wordlist(ciphertext, wordlist, label)
