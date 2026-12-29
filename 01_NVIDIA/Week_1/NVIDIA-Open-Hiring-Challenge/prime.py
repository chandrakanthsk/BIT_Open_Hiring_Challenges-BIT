try:
    n = int(input("Integer: "))
except (ValueError, EOFError):
    print("Enter a valid integer")
else:
    is_prime = n >= 2
    divisor = 2

    while divisor * divisor <= n:
        if n % divisor == 0:
            is_prime = False
            break
        divisor = divisor + 1

    if is_prime:
        print("Prime")
    else:
        print("Not prime")
