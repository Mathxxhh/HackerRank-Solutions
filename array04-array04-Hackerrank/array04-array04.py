n = int(input().strip())
rose = []
while len(rose) < n:
    rose.extend(map(int, input().split()))
rose = rose[:n]

double_digit = [x for x in rose if 10 <= abs(x) <= 99]

if double_digit:
    print(f"The rose he chose from the box is {max
    (double_digit)}")
else:
    print("Roses are not Found")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna