import math
import sys

data = sys.stdin.read().split()

a = int(data[0])
l = int(data[1])
w = int(data[2])
r = int(data[3])
base1 = int(data[4])
side = int(data[5])
base2 = int(data[6])

square_perimeter = 4 * a
rectangle_perimeter = 2 * (l + w)
circle_perimeter = math.floor(2 * math.pi * r * 100) / 100
triangle_perimeter = base1 + side + base2

print(f"Perimeter of Square:{square_perimeter}")
print(f"Perimeter of Rectangle:{rectangle_perimeter}")
print(f"Perimeter of Circle:{circle_perimeter:.2f}")
print(f"Perimeter of Triangle:{triangle_perimeter}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna