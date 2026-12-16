---
title: Encryption, signatures and HTTPS
minutes: 25
summary: Encryption with one shared key and with a key pair, digital signatures and message authentication codes, what HTTPS gives you, random tokens, and the golden rule of not inventing your own cryptography.
---

## Hashing is not encryption

A hash cannot be turned back; **encryption** can, with the right **key**. Encrypting turns readable **plaintext** into unreadable **ciphertext**; only someone with the key can decrypt it. Which tool fits?

| Goal | Tool |
| --- | --- |
| check a password without storing it | slow, salted hash |
| keep data secret but readable later | encryption |
| prove data was not changed and who sent it | MAC or signature |

## One shared key: symmetric encryption

With **symmetric** encryption the same key locks and unlocks, like a house key. It is fast and used for almost all data, with algorithms such as AES. The toy below uses XOR with a key as long as the message, only to show the idea of "the same key undoes it"; real systems use AES through a library.

```python run
import secrets

message = b"meet at 7"
key = bytes([7, 201, 33, 90, 14, 150, 66, 3, 120])    # secrets.token_bytes(len(message)) in real code
cipher = bytes(m ^ k for m, k in zip(message, key))
plain = bytes(c ^ k for c, k in zip(cipher, key))
print(cipher.hex())
print(plain)
```
```output
6aac442e2ef736234f
b'meet at 7'
```

The hard part of symmetric encryption is sharing the key safely: if you could send the key secretly, you could have sent the message.

## A key pair: asymmetric encryption

**Asymmetric** (public-key) cryptography gives each person a pair: a **public key** anyone may have and a **private key** that never leaves its owner. What the public key locks, only the private key opens. That solves key sharing: anyone can send you a secret using your public key. It is slow, so in practice it is used to agree on a fresh symmetric key, which then encrypts the data.

## Signatures and MACs: proving who and what

Turned the other way round, a key pair proves **who** wrote something: the private key makes a **digital signature**, and anyone can check it with the public key. That is how software updates, Git tags and HTTPS certificates are trusted.

Between parties that share a secret, a **message authentication code** (MAC) does the same job. A server that hands out a link must be able to tell whether someone changed it:

```python run
import hmac, hashlib

SECRET = b"server-side secret, never sent"

def sign(data):
    return hmac.new(SECRET, data.encode(), hashlib.sha256).hexdigest()[:16]

link = "download?file=report.pdf&user=ana"
tag = sign(link)
print(tag)
print(hmac.compare_digest(tag, sign(link)))                                   # untouched
print(hmac.compare_digest(tag, sign("download?file=salaries.pdf&user=ana")))  # changed
```
```output
63c004b7df4d0928
True
False
```

## What HTTPS gives you

The padlock in the browser means **HTTPS**: the connection uses TLS, which combines all of the above. The server proves its identity with a signed certificate, both sides agree on a fresh symmetric key with public-key cryptography, and then all traffic is encrypted and protected against changes. It protects data **on the way**; it says nothing about whether the site itself is honest or safe.

## Random tokens and the golden rule

Session ids, password-reset links and API keys must be impossible to guess. Use the `secrets` module, never `random`, which is predictable:

```python run
import secrets

token = secrets.token_urlsafe(32)
print(len(token), "characters,", "about 256 bits of randomness")
```
```output
43 characters, about 256 bits of randomness
```

The golden rule: **never invent your own cryptography**. Use well-known libraries and protocols (TLS, AES-GCM, Ed25519, bcrypt or Argon2) with their default settings. Even experts' new designs are often broken; the safe path is the boring, widely reviewed one.

<!-- quiz -->
1. You need to read customer addresses again later but keep them secret in the database. What fits?
   - [ ] A slow hash
   - [x] Encryption with a key kept outside the database
   - [ ] Base64
   > A hash cannot be turned back; encryption can, with the key.
2. In public-key cryptography, who can decrypt what was encrypted with your public key?
   - [ ] Anyone with your public key
   - [x] Only you, with your private key
   - [ ] Nobody
   > The public key locks; only the matching private key opens.
3. What does a MAC or signature on a link protect against?
   - [x] Someone changing the link without being noticed
   - [ ] Someone reading the link
   - [ ] The link expiring
   > Any change makes the check fail.
4. Which module should make a password-reset token?
   - [ ] `random`
   - [x] `secrets`
   - [ ] `hashlib`
   > random is predictable by design; secrets uses the operating system's secure randomness.
<!-- /quiz -->
