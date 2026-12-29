try:
    n = int(input("Integer: "))
except (ValueError, EOFError):
    print("Enter a valid integer")
else:
    if n < 0:
        print("Factorial requires a nonnegative integer")
    elif n > 1558:
        print("Maximum supported input is 1558")
    else:
        product = 1
        for factor in range(1, n + 1):
            product = product * factor
        print(product)
