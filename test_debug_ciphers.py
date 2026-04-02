#!/usr/bin/env python3
"""Test script to debug failing cipher inputs"""

import sys
import json
sys.path.insert(0, 'backend')

from modules.crypto_service import strategy_run

# Test cases - hex-looking strings
test_cases = [
    "6caf35a09c1ee2ff411eb26622ecfe1a",
    "2e68aa900ff2038f328bc5bc93aeaae0",
    "cc7d10182248de6a9555269251afb8ca",
]

print("Testing current crypto_service.strategy_run()...\n")

for i, ciphertext in enumerate(test_cases, 1):
    print(f"Test {i}: {ciphertext}")
    print(f"Length: {len(ciphertext)} chars")
    
    try:
        result = strategy_run(
            input_text=ciphertext,
            max_depth=5,
            flag_patterns=["flag{", "ctf{", "FLAG{"],
            timeout_ms=5000
        )
        print(f"Result: {json.dumps(result, indent=2)}")
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {e}")
    
    print("-" * 80)
