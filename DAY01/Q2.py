
numbers = input("enter list of numbers (comma-separated): ").split(",")
even_count = 0
odd_count = 0

for num in numbers:
    if int(num) % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)
