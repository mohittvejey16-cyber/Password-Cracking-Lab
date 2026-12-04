#!/usr/bin/env python3
"""
Lab step 2: hash the sample passwords three ways:
  - MD5            (fast, unsalted)   -> md5_hashes.txt
  - SHA-1          (fast, unsalted)   -> sha1_hashes.txt
  - PBKDF2-HMAC-SHA256, 200,000 iterations, random salt (slow, salted)
                                       -> pbkdf2_hashes.txt
PBKDF2 stands in for a modern "slow hash" (the same family as
bcrypt/scrypt/Argon2) using only Python's standard library, since this
lab environment has no internet access to install bcrypt.
"""
import hashlib
import os
import time

with open("passwords.txt") as f:
    passwords = [line.strip() for line in f if line.strip()]

PBKDF2_ITERS = 200_000

with open("md5_hashes.txt", "w") as md5f, \
     open("sha1_hashes.txt", "w") as sha1f, \
     open("pbkdf2_hashes.txt", "w") as pbkdf2f:

    for pwd in passwords:
        md5_hash = hashlib.md5(pwd.encode()).hexdigest()
        sha1_hash = hashlib.sha1(pwd.encode()).hexdigest()

        salt = os.urandom(16)
        t0 = time.perf_counter()
        pbkdf2_hash = hashlib.pbkdf2_hmac("sha256", pwd.encode(), salt, PBKDF2_ITERS)
        t1 = time.perf_counter()

        md5f.write(md5_hash + "\n")
        sha1f.write(sha1_hash + "\n")
        pbkdf2f.write(f"{salt.hex()}:{pbkdf2_hash.hex()}\n")

        print(f"{pwd:20s} MD5={md5_hash}  SHA1={sha1_hash}  "
              f"PBKDF2[{PBKDF2_ITERS} iters, {(t1-t0)*1000:.1f} ms]={pbkdf2_hash.hex()[:16]}...")

print("\nWrote md5_hashes.txt, sha1_hashes.txt, pbkdf2_hashes.txt")
