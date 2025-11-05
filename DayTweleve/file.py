# Log user input
text = input("Enter something: ")
with open("log.txt", "a") as file:
    file.write(text + "\n")

# Read file
with open("log.txt", "r") as file:
    print(file.read())
