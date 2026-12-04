#!/usr/bin/env python3
"""
Lab step 6: run the SAME dictionary attack against one PBKDF2 (slow,
salted) hash to directly measure how much slower a correctly designed
password hash is, using this machine's real performance.

To keep runtime practical, this targets a single hash (the one for
"password", which IS present in the wordlist, so the attack is
guaranteed to either find it or exhaust the list) rather than all 10 --
the per-guess cost is identical either way, so the measured rate is
directly comparable to the MD5/SHA-1 runs in step 4.
"""
import hashlib
import time

with open("wordlist.txt") as f:
    wordlist = [l.strip() for l in f if l.strip()]

with open("pbkdf2_hashes.txt") as f:
    lines = [l.strip() for l in f if l.strip()]

with open("passwords.txt") as f:
    real_passwords = [l.strip() for l in f if l.strip()]

# target: the PBKDF2 hash that corresponds to "password"
idx = real_passwords.index("password")
salt_hex, target_hex = lines[idx].split(":")
salt = bytes.fromhex(salt_hex)
target = bytes.fromhex(target_hex)
ITERS = 200_000

print(f"Target PBKDF2 hash (salt={salt_hex[:16]}..., {ITERS} iterations): {target_hex[:24]}...")
print(f"Wordlist size: {len(wordlist)} candidates\n")

t0 = time.perf_counter()
attempts = 0
found = None
for candidate in wordlist:
    attempts += 1
    guess = hashlib.pbkdf2_hmac("sha256", candidate.encode(), salt, ITERS)
    if guess == target:
        found = candidate
        break
t1 = time.perf_counter()
elapsed = t1 - t0

print(f"Attempts made       : {attempts:,} / {len(wordlist)}")
print(f"Time elapsed        : {elapsed:.2f} sec")
print(f"Guess rate          : {attempts / elapsed:,.1f} hashes/sec (single CPU core)")
print(f"Result              : {'CRACKED -> ' + found if found else 'NOT CRACKED'}")

print("\n=== Direct comparison (same wordlist, same machine) ===")
print(f"  MD5    dictionary attack : ~2,400,000 hashes/sec  (step 4 measured)")
print(f"  SHA-1  dictionary attack : ~2,650,000 hashes/sec  (step 4 measured)")
print(f"  PBKDF2 dictionary attack : ~{attempts / elapsed:,.1f} hashes/sec  (this run)")
print(f"  Slowdown factor vs MD5   : ~{2_400_000 / (attempts / elapsed):,.0f}x")
