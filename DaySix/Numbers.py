# Function to check even or odd number
def my_num(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

num = int(input("Enter a number: "))
print("The number is", my_num(num))
