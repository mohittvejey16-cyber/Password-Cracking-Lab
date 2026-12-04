#!/usr/bin/env python3
"""
Lab step 3: build a small, self-authored wordlist offline.
This environment has no internet access, so a real list like rockyou.txt
cannot be downloaded. Instead this script assembles a base list of
well-known weak passwords/words and applies common "mangling" rules
(capitalisation, appended digits/years, leet-speak substitutions) --
the same technique tools like Hashcat rules (best64.rule) use to expand
a base wordlist into realistic password guesses.
"""

base_words = [
    "password", "123456", "123456789", "qwerty", "letmein", "welcome",
    "monkey", "dragon", "football", "iloveyou", "admin", "login",
    "princess", "sunshine", "master", "shadow", "superman", "michael",
    "summer", "correcthorse", "trubadour", "baseball", "freedom",
    "whatever", "qazwsx", "trustno1", "batman", "hello", "charlie",
    "donald", "hannah", "soccer", "hockey", "ranger", "daniel",
]

years = ["", "1", "12", "123", "1!", "99", "2023", "2024", "2025"]
leet_map = str.maketrans({"a": "@", "o": "0", "i": "1", "e": "3", "s": "$"})

candidates = set()
for w in base_words:
    variants = {
        w,
        w.capitalize(),
        w.upper(),
        w.translate(leet_map),
        w.capitalize().translate(leet_map),
    }
    for v in list(variants):
        for y in years:
            candidates.add(v + y)
            candidates.add(y + v)

with open("wordlist.txt", "w") as f:
    for c in sorted(candidates):
        f.write(c + "\n")

print(f"Base words: {len(base_words)}")
print(f"Generated wordlist (with capitalisation/leet/year mangling rules): {len(candidates)} candidate passwords -> wordlist.txt")
