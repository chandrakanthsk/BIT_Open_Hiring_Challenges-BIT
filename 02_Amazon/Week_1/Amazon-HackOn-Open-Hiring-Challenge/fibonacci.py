try:
    n = int(input("Number of terms: "))
except (ValueError, EOFError):
    print("Enter a valid integer")
else:
    if n <= 0:
        print("Enter a positive count")
    elif n > 20578:
        print("Maximum supported input is 20578")
    else:
        current = 0
        following = 1
        for step in range(n):
            print(current)
            next_term = current + following
            current = following
            following = next_term
