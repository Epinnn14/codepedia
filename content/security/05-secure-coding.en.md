---
title: Writing code that fails safely
minutes: 25
summary: Error messages that help users but not attackers, logging without secrets, limits against floods and guessing, keeping dependencies updated, and a short checklist from the OWASP Top Ten.
---

## Fail safely

When something goes wrong, the program should end up in a **safe** state: deny access rather than allow it, stop rather than continue with half-checked data.

```python run
def can_edit(user, document):
    try:
        return document["owner"] == user["id"] or "editor" in user["roles"]
    except (KeyError, TypeError):
        return False   # missing data means no, never yes

print(can_edit({"id": 7, "roles": []}, {"owner": 7}))
print(can_edit({"id": 7, "roles": []}, {"owner": 8}))
print(can_edit({"id": 7}, {"owner": 8}))           # roles missing
print(can_edit(None, {"owner": 8}))               # not signed in
```
```output
True
False
False
False
```

## Errors: helpful to users, useless to attackers

A full traceback in the browser tells an attacker your file names, library versions and queries. Show users a short message and an id; keep the details in the server log, where you can look them up by that id.

```python run
import traceback

def handle_request(request_id):
    try:
        1 / 0
    except Exception:
        details = traceback.format_exc().splitlines()[-1]
        print("LOG", request_id, details)            # full details, server side only
        return f"Something went wrong. Please try again, or quote {request_id} to support."

print(handle_request("E-7F3A"))
```
```output
LOG E-7F3A ZeroDivisionError: division by zero
Something went wrong. Please try again, or quote E-7F3A to support.
```

## Logs without secrets

Logs are read by many people and kept for a long time, so never log passwords, tokens, full card numbers or personal data you do not need. Log **what happened** (who, what, when, result), and mask what must stay private:

```python run
def mask(value, keep=4):
    return "*" * max(0, len(value) - keep) + value[-keep:]

print("payment ok, card", mask("4111111111111111"), "for user 42")
print("api call with key", mask("sk-live-9f8e7d6c5b4a", keep=4))
```
```output
payment ok, card ************1111 for user 42
api call with key ****************5b4a
```

## Limits

Anything an attacker can repeat cheaply, they will: sign-in attempts, password-reset emails, expensive searches, uploads. Put **limits** on them: a maximum size for input and uploads, a timeout on slow work, and a rate limit per user or address, with a growing delay after failed sign-ins.

## Dependencies

Most of your code is other people's: libraries and their libraries. Known holes in old versions are the easiest way in. Keep a lock file, let Dependabot (from the Git track) propose updates, read the security advisories for what you use, and remove libraries you no longer need.

## A checklist from the OWASP Top Ten

The OWASP Top Ten lists the most common serious web flaws. A short version you can check against your own project:

- **Access control** checked on the server, for every object (the previous chapter).
- **Cryptography** done with standard libraries, HTTPS everywhere, passwords hashed slowly with a salt.
- **Injection** prevented with parameters and escaping.
- **Secure design**: threat model before building, least privilege, defence in depth.
- **Configuration**: no default passwords, debug mode off in production, secrets in the environment.
- **Components** kept up to date.
- **Sign-in**: rate limits, two-factor sign-in, safe password resets.
- **Integrity** of updates and pipelines: signed releases, protected branches, reviewed CI.
- **Logging and monitoring** that would notice an attack, without logging secrets.
- **Server-side requests** to addresses taken from user input treated as dangerous.

<!-- quiz -->
1. A permission check fails because a field is missing. What should it return?
   - [x] False: when in doubt, deny
   - [ ] True, so the user is not blocked
   - [ ] Whatever the last check returned
   > Failing safely means a missing answer is a no.
2. Why should users not see the full traceback?
   - [ ] It is too long
   - [x] It reveals internal details that help an attacker; it belongs in the server log
   - [ ] Browsers cannot show it
   > Give users a short message and an id that links to the logged details.
3. Which of these may be written to a log?
   - [ ] The password a user typed
   - [x] That user 42 signed in successfully at 10:02
   - [ ] A full API key
   > Log events, not secrets.
4. What is the easiest way in for attackers, according to most reports?
   - [ ] Breaking modern encryption
   - [x] Known holes in outdated dependencies and missing access checks
   - [ ] Guessing a 256-bit token
   > Boring mistakes, not clever maths, cause most breaches.
<!-- /quiz -->
