try:
    n = int(input("Integer: "))
except (ValueError, EOFError):
    print("Enter a valid integer")
else:
    remaining = abs(n)
    total = 0
    while remaining > 0:
        digit = remaining % 10
        total = total + digit
        remaining = remaining // 10
    print(total)
