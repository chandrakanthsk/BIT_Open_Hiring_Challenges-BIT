try:
    a = int(input("First: "))
    b = int(input("Second: "))
    c = int(input("Third: "))
except (ValueError, EOFError):
    print("Enter a valid integer")
else:
    largest = a
    if b > largest:
        largest = b
    if c > largest:
        largest = c
    print(largest)
