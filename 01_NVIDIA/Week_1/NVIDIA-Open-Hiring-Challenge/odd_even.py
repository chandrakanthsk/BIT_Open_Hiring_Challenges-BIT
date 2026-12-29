try:
    n = int(input("Integer: "))
except (ValueError, EOFError):
    print("Enter a valid integer")
else:
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")
