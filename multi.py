import sys

if len(sys.argv) != 2:
    print("Usage: python multiplication.py <number>")
    sys.exit(1)

x = int(sys.argv[1])

for i in range(1, 11):
    print(f"{x} x {i} = {x * i}")
