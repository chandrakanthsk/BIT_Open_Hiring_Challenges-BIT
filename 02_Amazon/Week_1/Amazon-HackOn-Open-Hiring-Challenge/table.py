try:
    n = int(input("Integer: "))
except (ValueError, EOFError):
    print("Enter a valid integer")
else:
    for multiplier in range(1, 11):
        print(n, "x", multiplier, "=", n * multiplier)
