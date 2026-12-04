#!/usr/bin/env python3
"""
Lab step 1: Generate a small, self-authored set of sample passwords
covering a realistic strength range (weak -> strong). These are NOT
real credentials from any system or person -- they are created purely
for this offline, authorized cracking exercise.
"""

samples = [
    "123456",
    "password",
    "qwerty",
    "iloveyou",
    "Summer2024",
    "Dragon99",
    "P@ssw0rd!",
    "correcthorse",
    "Tr@ff1c92",
    "xK9$mQ2vLp7#Rw4n",  # long random passphrase, control case
]

with open("passwords.txt", "w") as f:
    for p in samples:
        f.write(p + "\n")

print(f"Generated {len(samples)} sample passwords -> passwords.txt")
for i, p in enumerate(samples, 1):
    print(f"  {i:2d}. {p}")
