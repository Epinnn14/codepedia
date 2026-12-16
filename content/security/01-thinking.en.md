---
title: Thinking like an attacker
minutes: 20
summary: What security protects (confidentiality, integrity, availability), threat modelling with four questions, the attack surface, and the principles of least privilege and defence in depth.
---

## What we protect

Security is about keeping three promises, often called the **CIA triad**:

- **Confidentiality**: only the right people can read the data (your messages, your grades, a customer's address).
- **Integrity**: nobody can change data without permission (a bank balance, an exam score, the code you deploy).
- **Availability**: the system works when people need it (the site is not knocked offline).

Most attacks break one of these, and most defences protect one of them.

## Four questions: threat modelling

Before writing defences, ask:

1. **What are we building?** Draw the parts and where data flows: the browser, the server, the database, third-party services.
2. **What can go wrong?** For each flow: can someone read it, change it, fake who they are, or flood it?
3. **What will we do about it?** Prevent, detect, or accept a risk on purpose.
4. **Did we do a good job?** Check, test, and revisit when the system changes.

A school grades site, for example: students must not read each other's grades (confidentiality), must not change their own (integrity), and the site must stay up during exam week (availability).

## The attack surface

The **attack surface** is every place where input enters your system: forms, URLs, uploaded files, cookies, API calls, even file names and environment variables. **All input is untrusted** until checked, including input from your own front end, because an attacker can send any request without using your pages at all.

```python run
def parse_quantity(text):
    """Accept only what we expect; reject everything else with a clear message."""
    if not text.isdigit():
        raise ValueError(f"quantity must be a whole number, got {text!r}")
    qty = int(text)
    if not 1 <= qty <= 99:
        raise ValueError(f"quantity must be between 1 and 99, got {qty}")
    return qty

for raw in ["3", "0", "-5", "2; DROP TABLE orders", "1000000"]:
    try:
        print(raw, "->", parse_quantity(raw))
    except ValueError as e:
        print(raw, "-> rejected:", e)
```
```output
3 -> 3
0 -> rejected: quantity must be between 1 and 99, got 0
-5 -> rejected: quantity must be a whole number, got '-5'
2; DROP TABLE orders -> rejected: quantity must be a whole number, got '2; DROP TABLE orders'
1000000 -> rejected: quantity must be between 1 and 99, got 1000000
```

Checking against what is **allowed** (an allow-list: digits, in a range) is much safer than trying to list everything that is forbidden.

## Two principles

- **Least privilege**: give every user, program and key only the access it needs. A report script gets a read-only database account; a CI token can deploy one site, not your whole account.
- **Defence in depth**: assume any single protection can fail, and add layers. Validate input **and** use safe queries **and** limit the database account **and** keep backups.

Security is not a feature added at the end: it is a habit in every chapter you have read, from `.gitignore` for secrets to transactions that keep data consistent.

<!-- quiz -->
1. A student changes their own exam score in the database. Which promise is broken?
   - [ ] Confidentiality
   - [x] Integrity
   - [ ] Availability
   > Integrity means data cannot be changed without permission.
2. Why is input from your own website's form still untrusted on the server?
   - [x] Anyone can send requests to the server directly, without the form
   - [ ] Browsers change the input
   - [ ] Forms are always slow
   > The server must check everything it receives, wherever it seems to come from.
3. A nightly report script only reads data. What does least privilege say?
   - [ ] Give it an administrator account to avoid errors
   - [x] Give it a read-only account
   - [ ] Give it the same account as the web server
   > If the script is ever abused, it cannot change or delete anything.
4. Which is the safer way to validate a quantity?
   - [x] Accept only whole numbers in an allowed range
   - [ ] Reject inputs that contain the word DROP
   - [ ] Accept everything and fix it later
   > Allow-lists describe what is valid; block-lists always miss something.
<!-- /quiz -->
