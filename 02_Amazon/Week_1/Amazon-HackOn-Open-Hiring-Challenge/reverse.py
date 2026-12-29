try:
    n = int(input("Integer: "))
except (ValueError, EOFError):
    print("Enter a valid integer")
else:
    remaining = abs(n)
    reverse = 0
    while remaining > 0:
        digit = remaining % 10
        reverse = reverse * 10 + digit
        remaining = remaining // 10

    if n < 0:
        reverse = -reverse
    print(reverse)
