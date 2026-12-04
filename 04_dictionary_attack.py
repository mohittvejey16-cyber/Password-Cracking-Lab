#!/usr/bin/env python3
"""
Lab step 4: dictionary attack.
For each target hash file (MD5, SHA-1), hash every candidate in
wordlist.txt and check for a match. This is a real attack against
real (self-generated) hashes -- not a simulation of output.
"""
import hashlib
import time

with open("passwords.txt") as f:
    real_passwords = [line.strip() for line in f if line.strip()]

with open("wordlist.txt") as f:
    wordlist = [line.strip() for line in f if line.strip()]

with open("md5_hashes.txt") as f:
    md5_targets = [line.strip() for line in f if line.strip()]

with open("sha1_hashes.txt") as f:
    sha1_targets = [line.strip() for line in f if line.strip()]


def run_attack(targets, hash_fn, label):
    remaining = set(targets)
    cracked = {}
    t0 = time.perf_counter()
    attempts = 0
    for candidate in wordlist:
        if not remaining:
            break
        h = hash_fn(candidate.encode()).hexdigest()
        attempts += 1
        if h in remaining:
            cracked[h] = candidate
            remaining.discard(h)
    t1 = time.perf_counter()

    print(f"\n=== Dictionary attack: {label} ===")
    print(f"Wordlist size      : {len(wordlist)} candidates")
    print(f"Target hashes       : {len(targets)}")
    print(f"Hashes attempted    : {attempts}")
    print(f"Time elapsed        : {(t1 - t0) * 1000:.2f} ms")
    print(f"Guess rate          : {attempts / (t1 - t0):,.0f} hashes/sec (single CPU core, pure Python)")
    print(f"Cracked             : {len(cracked)} / {len(targets)}")
    for h, p in cracked.items():
        print(f"  {h}  ->  {p}")
    uncracked = [h for h in targets if h not in cracked]
    if uncracked:
        print(f"Not cracked by dictionary attack ({len(uncracked)}):")
        for h in uncracked:
            print(f"  {h}")
    return cracked, uncracked


md5_cracked, md5_uncracked = run_attack(md5_targets, hashlib.md5, "MD5")
sha1_cracked, sha1_uncracked = run_attack(sha1_targets, hashlib.sha1, "SHA-1")
