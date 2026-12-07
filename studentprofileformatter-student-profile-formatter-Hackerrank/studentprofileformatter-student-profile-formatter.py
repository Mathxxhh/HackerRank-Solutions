data = input().split(maxsplit=4)

roll = int(data[0])
cgpa = float(data[1])
section = data[2]
name = data[3]
address = data[4]

cgpa = int(cgpa * 10) / 10

print(f"[TAG-{roll}-{section}] {name}: {address} (${cgpa:.1f})")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna