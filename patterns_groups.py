# Patterns and Groups

import re

# Character classes
print("=== Character Classes ===")
text = "Hello World 123 !@#"
letters = re.findall(r"[a-zA-Z]+", text)
print(f"  Letters only: {letters}")
not_digits = re.findall(r"[^0-9 ]+", text)
print(f"  Not digits: {not_digits}")

# Quantifiers
print("\n=== Quantifiers ===")
text = "color colour colouur"
result = re.findall(r"colou?r", text)
print(f"  colou?r: {result}")
result = re.findall(r"colou+r", text)
print(f"  colou+r: {result}")
result = re.findall(r"colou*r", text)
print(f"  colou*r: {result}")

text = "1 22 333 4444 55555"
result = re.findall(r"\b\d{3}\b", text)
print(f"  Exactly 3 digits: {result}")
result = re.findall(r"\b\d{2,4}\b", text)
print(f"  2 to 4 digits: {result}")

# Groups and capturing
print("\n=== Groups ===")
text = "John is 30, Jane is 25"
matches = re.findall(r"(\w+) is (\d+)", text)
print(f"  Name-age pairs: {matches}")

result = re.search(r"(\w+) is (\d+)", text)
print(f"  Full match: {result.group()}")
print(f"  Name: {result.group(1)}")
print(f"  Age: {result.group(2)}")

# Named groups
print("\n=== Named Groups ===")
pattern = r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})"
result = re.search(pattern, "Today is 2024-03-15")
print(f"  Year: {result.group('year')}")
print(f"  Month: {result.group('month')}")
print(f"  Day: {result.group('day')}")

# Sub and compile
print("\n=== Sub and Compile ===")
text = "Call 555-1234 or 555-5678"
cleaned = re.sub(r"\d{3}-\d{4}", "XXX-XXXX", text)
print(f"  Redacted: {cleaned}")

pattern = re.compile(r"\b[A-Z][a-z]+\b")
names = pattern.findall("Alice met Bob and Charlie")
print(f"  Compiled findall: {names}")
replaced = pattern.sub("NAME", "Alice met Bob")
print(f"  Compiled sub: {replaced}")
