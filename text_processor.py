# Text Processor

import re

# Sample data
emails = [
  "user@acme.com",
  "bad-email@",
  "alice.smith@weyland.co.uk",
  "not an email",
  "bob@globex.com",
]

# Email validation
print("=== Email Validation ===")
email_pat = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
for email in emails:
  valid = "valid" if re.match(email_pat, email) else "invalid"
  print(f"  {email:30s} -> {valid}")

# Phone number extraction
print("\n=== Phone Extraction ===")
text = """Contact us:
  Office: (555) 123-4567
  Cell: 555.987.6543
  Fax: 555-111-2222
  Alt: 5551234567"""

phone_pat = r"\(?\d{3}\)?[.\s-]?\d{3}[.\s-]?\d{4}"
phones = re.findall(phone_pat, text)
for phone in phones:
  print(f"  Found: {phone}")

# Log parsing
print("\n=== Log Parsing ===")
logs = [
  "2024-03-15 10:30:45 ERROR Database connection failed",
  "2024-03-15 10:31:00 INFO  Server restarted",
  "2024-03-15 10:31:15 WARN  High memory usage: 85%",
]

log_pat = r"(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) (\w+)\s+(.+)"
for log in logs:
  m = re.match(log_pat, log)
  if m:
    print(f"  [{m.group(3):5s}] {m.group(2)} - {m.group(4)}")

# Text cleanup
print("\n=== Text Cleanup ===")
messy = "  Hello    World   from   Python  "
clean = re.sub(r"\s+", " ", messy).strip()
print(f"  Normalized: '{clean}'")

html = "<p>Hello <b>World</b>!</p>"
plain = re.sub(r"<[^>]+>", "", html)
print(f"  No HTML: '{plain}'")

csv_line = "John, Smith , 30 , New York"
fixed = re.sub(r"\s*,\s*", ",", csv_line)
print(f"  Clean CSV: '{fixed}'")

# Summary
print("\n=== Summary ===")
valid = [e for e in emails if re.match(email_pat, e)]
print(f"  Valid emails: {len(valid)}/{len(emails)}")
print(f"  Phones found: {len(phones)}")
print(f"  Logs parsed: {len(logs)}")
