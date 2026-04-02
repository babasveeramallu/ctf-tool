#!/usr/bin/env python3
"""
Test the improved crypto system with real-world ciphers.
This tests the cases user tried earlier that failed.
"""
import sys
from backend.modules.crypto_service import strategy_run

# Test cases from user's earlier attempts
test_cases = [
    # (input_text, description, should_contain)
    ("0x73636f7270696f6e", "hex scorpion", "scorpion"),
    ("c2NyaWJibGU=", "base64 scribble", "scribble"),
    ("01110011 01100101 01100011 01110101 01110010 01100101 01101100 01111001", "binary securely", "securely"),
    # Decimal ASCII: 83, 99, 111, 114, 112, 105, 111, 110 = "Scorpion"
    ("83 99 111 114 112 105 111 110", "decimal scorpion", "scorpion"),
    # Simple decimal: 104 101 108 108 111 = "hello"
    ("104 101 108 108 111", "decimal hello", "hello"),
]

print("=" * 70)
print("TESTING IMPROVED CRYPTO SYSTEM")
print("=" * 70)

passed = 0
failed = 0

for input_text, description, expected in test_cases:
    print(f"\n▶ Test: {description}")
    print(f"  Input: {input_text[:60]}{'...' if len(input_text) > 60 else ''}")
    
    try:
        result = strategy_run(
            input_text=input_text,
            max_depth=5,
            flag_patterns=["flag{.*}", "ctf{.*}"],
            timeout_ms=5000,  # Reduced timeout to avoid hanging
            max_candidates=5
        )
        
        best_output = result.get("best_output", "").lower()
        candidates = result.get("candidates", [])
        
        print(f"  Best output: {best_output[:60]}{'...' if len(best_output) > 60 else ''}")
        print(f"  Method: {result.get('best_method')}")
        print(f"  Candidates found: {len(candidates)}")
        
        if expected.lower() in best_output:
            print(f"  ✅ PASS - Found '{expected}'")
            passed += 1
        else:
            print(f"  ❌ FAIL - Expected '{expected}' not found")
            print(f"     Top 3 candidates:")
            for i, cand in enumerate(candidates[:3], 1):
                score = cand.get("score", 0)
                output = cand.get("output", "")[:40]
                print(f"       {i}. [{score:.1f}] {output}...")
            failed += 1
    except KeyboardInterrupt:
        print(f"  ❌ INTERRUPTED (likely hanging mono_sub)")
        failed += 1
    except Exception as e:
        print(f"  ❌ ERROR: {type(e).__name__}: {str(e)[:60]}")
        failed += 1

print("\n" + "=" * 70)
print(f"RESULTS: {passed} passed, {failed} failed out of {passed + failed} tests")
print("=" * 70)

sys.exit(0 if failed == 0 else 1)
