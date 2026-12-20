# Name: Alisha
# Roll Number: 10142
# Unit: 1
# Question Number: 1.2 - Text Forensics & Password Policy Auditor

import re

paragraph = input("Enter a multi-word paragraph: ").strip()
password = input("Enter a candidate password: ")
email = input("Enter an email to mask: ").strip()
phone = input("Enter a phone number to mask: ").strip()

# ---------- Text analysis ----------
words = [w.strip(".,!?;:\"'()") for w in paragraph.split()]
words = [w for w in words if w]
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

upper = sum(c.isupper() for c in paragraph)
lower = sum(c.islower() for c in paragraph)
digits = sum(c.isdigit() for c in paragraph)
spaces = sum(c.isspace() for c in paragraph)
special = len(paragraph) - upper - lower - digits - spaces

palindromes = sorted({w.lower() for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
reversed_words = [w[::-1] for w in words]
reversed_sentence = " ".join(paragraph.split()[::-1])

# ---------- Masking using slicing ----------
name, _, domain = email.partition("@")
masked_email = name[:1] + "*" * max(len(name) - 1, 0) + ("@" + domain if domain else "")
masked_phone = "*" * max(len(phone) - 4, 0) + phone[-4:]

print("\n" + "=" * 50)
print("TEXT FORENSICS REPORT")
print("=" * 50)
print(f"Word count        : {len(words)}")
print(f"Sentence count    : {len(sentences)}")
print(f"Total characters  : {len(paragraph)}")
print(f"Uppercase letters : {upper}")
print(f"Lowercase letters : {lower}")
print(f"Digits            : {digits}")
print(f"Special symbols   : {special}")
print(f"Spaces            : {spaces}")
print(f"Palindrome words  : {', '.join(palindromes) if palindromes else 'None'}")
print(f"Reversed words    : {' '.join(reversed_words)}")
print(f"Word order flipped: {reversed_sentence}")
print(f"First 20 chars    : {paragraph[:20]}...")
print(f"Masked email      : {masked_email}")
print(f"Masked phone      : {masked_phone}")

# ---------- Password audit ----------
rules = [
    ("Length >= 10", len(password) >= 10),
    ("Has uppercase AND lowercase", any(c.isupper() for c in password) and any(c.islower() for c in password)),
    ("Has a digit", any(c.isdigit() for c in password)),
    ("Has a symbol", any(not c.isalnum() and not c.isspace() for c in password)),
    ("No spaces", " " not in password),
]
score = sum(ok for _, ok in rules)

print("\n" + "=" * 50)
print("PASSWORD POLICY AUDIT")
print("=" * 50)
for rule, ok in rules:
    print(f"[{'PASS' if ok else 'FAIL'}] {rule}")
if score == 5:
    label = "Very Strong"
elif score >= 4:
    label = "Strong"
elif score >= 3:
    label = "Medium"
else:
    label = "Weak"
print(f"Strength score: {score}/5 ({label})")
