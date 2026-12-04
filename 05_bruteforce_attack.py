#!/usr/bin/env python3
"""
Lab step 5: brute-force (mask) attack on the 3 hashes the dictionary
attack did not recover, plus a keyspace-growth analysis.

A full brute force over all printable characters at 9-16 characters is
computationally infeasible to actually run on a single CPU core in this
lab, so this script:
  1. Actually RUNS an exhaustive brute force over a small, bounded
     keyspace (lowercase letters + digits, length 1-5) against the 3
     remaining hashes, to real-world-measure this machine's guesses/sec.
  2. Uses that REAL measured rate to calculate (not simulate) how long
     full keyspaces of increasing size would take -- the same estimate
     a working pentester makes before deciding whether brute force is
     worth attempting.
"""
import hashlib
import itertools
import string
import time

with open("md5_hashes.txt") as f:
    all_md5 = [l.strip() for l in f if l.strip()]
with open("passwords.txt") as f:
    all_pw = [l.strip() for l in f if l.strip()]

# the 3 that survived the dictionary attack (from step 4 output)
remaining_pw = ["P@ssw0rd!", "Tr@ff1c92", "xK9$mQ2vLp7#Rw4n"]
remaining = {hashlib.md5(p.encode()).hexdigest(): p for p in remaining_pw}
print("Target hashes carried over from the dictionary attack:")
for h, p in remaining.items():
    print(f"  {h}  (length {len(p)})")

# ---- 1. REAL exhaustive brute force over a small bounded keyspace ----
charset = string.ascii_lowercase + string.digits
print(f"\n=== Brute-force run: charset=[a-z0-9] ({len(charset)} chars), lengths 1-5 ===")
found = {}
t0 = time.perf_counter()
attempts = 0
for length in range(1, 6):
    for combo in itertools.product(charset, repeat=length):
        candidate = "".join(combo)
        h = hashlib.md5(candidate.encode()).hexdigest()
        attempts += 1
        if h in remaining and h not in found:
            found[h] = candidate
t1 = time.perf_counter()
elapsed = t1 - t0
rate = attempts / elapsed

print(f"Total guesses tried : {attempts:,}")
print(f"Time elapsed        : {elapsed:.2f} sec")
print(f"Measured rate       : {rate:,.0f} guesses/sec (single CPU core, pure Python, unoptimised)")
print(f"Cracked in this pass: {len(found)} / {len(remaining)}")
if not found:
    print("  (expected: none of the 3 remaining passwords fit a-z0-9 length<=5, "
          "they use mixed case, symbols, and/or length 9-16)")

# ---- 2. Use the REAL measured rate to calculate keyspace times ----
print("\n=== Keyspace growth, calculated from the measured rate above ===")
scenarios = [
    ("lowercase only",            26,  6),
    ("lowercase+digits",          36,  8),
    ("mixed case+digits",         62,  9),
    ("mixed case+digits+symbols", 95,  9),
    ("mixed case+digits+symbols", 95, 16),
]
for desc, base, length in scenarios:
    keyspace = base ** length
    seconds = keyspace / rate
    days = seconds / 86400
    years = days / 365
    if years > 1_000_000:
        human = f"{years:,.3e} years"
    elif days > 1:
        human = f"{days:,.1f} days"
    else:
        human = f"{seconds:,.2f} sec"
    print(f"  {desc:28s} len={length:2d}  keyspace={keyspace:,.3e}  "
          f"est. time @ {rate:,.0f} g/s  -> {human}")
