try:
    n = int(input("Integer: "))
except (ValueError, EOFError):
    print("Enter a valid integer")
else:
    if n < 0:
        print("Enter a nonnegative integer")
    else:
        total = 0
        for number in range(1, n + 1):
            total = total + number
        print(total)
