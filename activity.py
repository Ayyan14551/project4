# Python program to count digits using a while loop

# Get input from user

num = int(input("Enter a number: "))

# Make sure the number is positive for counting

n = abs(num)

# Initialize digit count

count = 0

# Special case if number is 0
if n == 0:
 count = 1
else:
 # Count digits using while loop
 while n > 0:
    n = n // 10
    count += 1
    print("Total number of digits:", count)