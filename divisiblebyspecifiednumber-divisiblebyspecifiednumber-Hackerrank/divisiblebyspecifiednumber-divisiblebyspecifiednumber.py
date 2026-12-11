arr = list(map(int, input().split()))[:n]
divisor = int(input().strip())

divisible = [x for x in arr if x % divisor == 0]
count = len(divisible)
total = sum(divisible)
elements_str = " ".join(map(str, divisible))

print(f"The elements that are divisible by {divisor} is 
print(f"The Count of the value that is divisible by 
print(f"The Sum of value that is divisible by {divisor} is 
n = int(input().strip())
{elements_str}")
{divisor} is {count}")
{total}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna