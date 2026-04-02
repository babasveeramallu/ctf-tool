#!/usr/bin/env python3
"""Test password cracking against the three NCL ciphertexts"""

import sys
import binascii
sys.path.insert(0, 'backend')

from modules.password_crack_service import crack_password_encrypted

test_cases = [
    "6caf35a09c1ee2ff411eb26622ecfe1a",
    "2e68aa900ff2038f328bc5bc93aeaae0",
    "cc7d10182248de6a9555269251afb8ca",
]

wordlist = "rockyou_2025_05.txt"

print(f"Testing password cracking with {wordlist}...\n")

for i, ciphertext in enumerate(test_cases, 1):
    print(f"Test {i}: {ciphertext}")
    
    result = crack_password_encrypted(ciphertext, wordlist, timeout_ms=30000, max_attempts=100000)
    
    if result["success"]:
        print(f"✓ SUCCESS!")
        print(f"  Password: {result['password']}")
        print(f"  Plaintext: {repr(result['plaintext'])}")
        print(f"  Method: {result['method']}")
        print(f"  Attempts: {result['attempts']}")
    else:
        print(f"✗ FAILED")
        print(f"  Error: {result['error']}")
        print(f"  Attempts: {result['attempts']}")
    
    print()
