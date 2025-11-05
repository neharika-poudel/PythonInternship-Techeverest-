# Function to find factorial
def fact_num(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

num = int(input("Enter a number: "))
print("Factorial of", num, "is", fact_num(num))
