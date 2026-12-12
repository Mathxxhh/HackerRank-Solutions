tokens = open(0).read().split()
n = int(tokens[0])
arr = sorted(int(x) for x in tokens[1:n+1])
print(*arr)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna