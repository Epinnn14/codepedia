---
title: Storing passwords
minutes: 30
summary: Why passwords are never stored as they are, what a hash function does, why a plain fast hash is not enough, salts, slow key derivation, comparing safely, and what users can do (password managers and two-factor sign-in).
---

## Never store the password itself

Databases leak: through a bug, a stolen backup or a careless export. If the passwords are stored as typed, every account is lost at once, and because people reuse passwords, their email and bank accounts too. So a server never stores the password, only something that lets it **check** one.

## Hash functions

A **cryptographic hash function** turns any input into a fixed-size fingerprint. It is easy to compute, but practically impossible to turn back, and a tiny change in the input changes the whole output.

```python run
import hashlib

for text in ["sari123", "sari124", "a much longer password, but the same length of hash"]:
    print(hashlib.sha256(text.encode()).hexdigest()[:32], len(hashlib.sha256(text.encode()).hexdigest()))
```
```output
ec0dbbe4afd86f8e1c3e9810f5ebd7a1 64
5a59cd3df8ea3cd061bbbadff8a9ca20 64
5edbccf6a0ffd9e77d1a1b7ea3e5f3e3 64
```

At sign-up the server stores the hash; at sign-in it hashes what was typed and compares. The password itself is never kept.

## Why a plain hash is not enough

Two problems remain. First, the same password always gives the same hash, so attackers precompute the hashes of millions of common passwords and simply look yours up. Second, SHA-256 is **fast**: a graphics card tries billions of guesses per second.

<!-- diagram: hash-salt -->

The fixes:

- a **salt**: a random value per user, stored next to the hash and mixed into it, so equal passwords get different hashes and precomputed tables are useless;
- a **slow** hash: repeat the work many thousands of times (or use a function designed to be slow, such as bcrypt, scrypt or Argon2), so each guess costs the attacker real time.

```python run
import hashlib, hmac, secrets

ROUNDS = 20_000   # real systems use far more, tuned to take about 0.1 s

def slow_hash(password, salt):
    """PBKDF2 with one block, written out to show the idea; use a library in real code."""
    key = block = hmac.new(password.encode(), salt + b"\x00\x00\x00\x01", hashlib.sha256).digest()
    for _ in range(ROUNDS - 1):
        block = hmac.new(password.encode(), block, hashlib.sha256).digest()
        key = bytes(a ^ b for a, b in zip(key, block))
    return key

salt_ana, salt_budi = b"salt-for-ana-01", b"salt-for-budi-02"   # secrets.token_bytes(16) in real code
print(slow_hash("sunflower", salt_ana).hex()[:24])
print(slow_hash("sunflower", salt_budi).hex()[:24])   # same password, different hash
```
```output
1ff3bb181c50ff12204e8d51
e516d184ea069ecce3587d9b
```

In real code, never write this yourself: use `hashlib.pbkdf2_hmac`, or a library such as `bcrypt` or `argon2-cffi`, which choose safe settings.

## Checking a password

To check a sign-in, compute the slow hash of the typed password with the user's stored salt and compare. Use `hmac.compare_digest`, which takes the same time whatever the input, so an attacker cannot learn from timing how many characters matched.

```python run
import hashlib, hmac

def check(typed, salt, stored):
    candidate = hashlib.sha256(salt + typed.encode()).digest()   # stands in for the slow hash
    return hmac.compare_digest(candidate, stored)

salt = b"salt-for-ana-01"
stored = hashlib.sha256(salt + b"sunflower").digest()
print(check("sunflower", salt, stored), check("Sunflower", salt, stored))
```
```output
True False
```

When sign-in fails, say "wrong email or password", not which one was wrong, and slow down or lock after many failures.

## What users can do

Long passwords beat clever ones, a **password manager** makes a different strong password for every site, and **two-factor sign-in** (a code from an app or a security key) stops an attacker who has the password. As a developer, offer both, and never limit password length to something short.

<!-- quiz -->
1. Why does a server store a hash instead of the password?
   - [x] If the database leaks, the passwords themselves are not revealed
   - [ ] Hashes are shorter to store
   - [ ] To make sign-in faster
   > The server only needs to check a password, not to know it.
2. What does a salt prevent?
   - [ ] Slow sign-ins
   - [x] Equal passwords having equal hashes, and lookups in precomputed tables
   - [ ] Users forgetting their password
   > Each user's random salt makes every hash unique.
3. Why should password hashing be slow on purpose?
   - [x] Each guess then costs an attacker real time, so billions of guesses become impossible
   - [ ] To save electricity
   - [ ] Fast hashes are less accurate
   > The user waits a fraction of a second once; the attacker waits for every guess.
4. Why use `hmac.compare_digest` instead of `==` for the comparison?
   - [ ] It is shorter
   - [x] It takes the same time whatever the input, so timing reveals nothing
   - [ ] == does not work on bytes
   > == stops at the first different byte, which can leak information.
<!-- /quiz -->
