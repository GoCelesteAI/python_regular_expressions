# Regex Basics

import re

# Search for patterns
print("=== Search ===")

text = "The quick brown fox jumps over the lazy dog"
result = re.search(r"fox", text)
print(f"  Found '{result.group()}' at position {result.start()}")

result = re.search(r"cat", text)
print(f"  Search for 'cat': {result}")

# Match at start of string
print("\n=== Match ===")
line = "Python 3.12 is awesome"
result = re.match(r"Python", line)
print(f"  Starts with Python: {result.group()}")

result = re.match(r"awesome", line)
print(f"  Match 'awesome' at start: {result}")

# Find all occurrences
print("\n=== Find All ===")
text = "Call 555-1234 or 555-5678 today"
phones = re.findall(r"\d{3}-\d{4}", text)
print(f"  Phone numbers: {phones}")

words = re.findall(r"[A-Z][a-z]+", "Hello World From Python")
print(f"  Capitalized words: {words}")

# Metacharacters
print("\n=== Metacharacters ===")
text = "Order 42 shipped on 2024-01-15"
digits = re.findall(r"\d+", text)
print(f"  All digits: {digits}")

words = re.findall(r"\w+", "hello world! foo@bar")
print(f"  All words: {words}")

spaces = re.split(r"\s+", "hello   world   python")
print(f"  Split on spaces: {spaces}")

# Dot and anchors
print("\n=== Dot and Anchors ===")
result = re.findall(r"h.t", "hat hit hot hut")
print(f"  h.t matches: {result}")

lines = ["Error: disk full", "Warning: low memory", "Error: timeout"]
errors = [l for l in lines if re.match(r"^Error", l)]
print(f"  Error lines: {errors}")
