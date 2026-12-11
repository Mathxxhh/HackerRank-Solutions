num = int(input())
arr = list(map(int, input().split()))[:num]

before_str = " ".join(map(str, arr))
replaced = [1 if x % 2 != 0 else 0 for x in arr]
after_str = " ".join(map(str, replaced))

print(f"Before Replacement of value 0 and 1:{before_str}")
print(f"After Replacement of value 0 and 1:{after_str}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna