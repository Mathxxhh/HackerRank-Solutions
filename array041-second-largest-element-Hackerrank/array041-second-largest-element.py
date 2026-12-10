n = int(input())
arr = []

while len(arr) < n:
    arr.extend(map(int, input().split()))

first = float("-inf")
second = float("-inf")

for x in arr[:n]:
    if x > first:
        second = first
        first = x
    elif x > second and x != first:
        second = x

print(f"The Second Largest Number is {second}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna