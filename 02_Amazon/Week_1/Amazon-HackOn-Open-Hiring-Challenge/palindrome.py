try:
    n = int(input("Integer: "))
except (ValueError, EOFError):
    print("Enter a valid integer")
else:
    remaining = n
    reverse = 0
    while remaining > 0:
        digit = remaining % 10
        reverse = reverse * 10 + digit
        remaining = remaining // 10

    if reverse == n:
        print("Palindrome")
    else:
        print("Not a palindrome")
