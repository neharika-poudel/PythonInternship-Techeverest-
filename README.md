# Python Learning
This repo is for my internship as a python developer.
## Day 1
## What is python and why we use it?
    Python is a high-level programming language that is simple, easy to read, and widely used in fields like web development, data science, automation, artificial intelligence, app development, and more.Python is like the English language, so it is very simple and easy to learn for beginners because of its syntax. Python was first established in the 1980s, and it was launched by Guido Van Rossum in 1991, inspired by the comedy group called Monty Python’s Flying Circus. Its first version was released in 1994.

### Python has a broad scope, such as:
    •   It helps in game development, app development, web development, websites, APIs, and GUI interfaces.
    •   It has multiple libraries which help in various sectors.
    •   It is an interpreted language which means no compilation is needed. Python converts code into bytecode directly, so it does not need compilation like Java, C, or C#.
    •   It is a simple language and beginner-friendly.
    •   It is platform-independent, which means the same scripting language can be run on different operating systems (Mac, Linux, Windows).
    •   It has large standard libraries (e.g., GUI frameworks).

#### Writing Comments in Python
    We can write comments in Python using the symbol #.

## Python Data Types
    Python has the following built-in data types:

a. Numeric Types
 Used to store numbers (int, float, complex).

    int → Integer numbers
    a = 10

    float → Decimal numbers
    b = 3.14

    complex → Complex numbers
    c = 2 + 3j

b. Text Type
    Stores sequence of characters (str).

    name = "neha"
    print(name)

c. Sequence Types
    Ordered collections (list, tuple, range).

    my_list = ["apple", "banana"]    
    my_tuple = ("red", "blue")        
    range = range(5)              
     

d. Set Types
    Unordered collections of unique items Unordered, no duplicates

    my_set = {1, 2, 3, 4}

e. Mapping Type
    dict → Key-value pairs

    student = {"name": "neharika", "age": 21}

f. Boolean Type
    bool → True or False

    a = 10
    b = 5

    print(a > b)        # Output: True
    print(a == b)       # Output: False 

## Day 2

### variables in python
    •   A variable is a name that stores a value.
    •   You don’t need to declare type (Python is dynamically types).

### Variable Rules
    •   A variable name must start with a letter or an underscore _.
    •   It can contain letters, numbers, and underscores.
    •   Spaces are not allowed in variable names.
    •   Variable names are case-sensitive.
       
    my_var=["neha","roshni","santosh" ,"sruti"]
    a,b,c,d=my_var
    print(a)
    print(b)
    print(c)
    print(d)

### Same value for multiple variables
    x=y=z="neha"
    print(x)
    print(y)
    print(z)

### variable addition and concatenate
    x="python"
    y="Is"
    z="Awesome"
    print(x,y,z)
    print(x+y+z)

    x="python "
    y="Is "
    z="Awesome "
    print(x+y+z)

### Global variables  
    #This is a global variable
        greet = "Hello"

        def my_name():
        print(greet)  

        my_name()
        print(greet)  #####Using the global variable outside the function

        def my_name():
        greet = "Hello"  #####This is a local variable
        print(greet)

        my_name()
        print(greeting) #####This won't work because local variable can not run outside the function.

## python Arithmetic and comparison operators

### Arithmetic operators
        a = 10
        b = 3

        print(a + b)         
        print(a - b)       
        print(a * b)   
        print(a / b)        
        print(a // b)  
        print(a % b)          
        print(a ** b) 

### Comparison operators 
        x = 5
        y = 8
        Equal to      (x == y)                # False
        Not equal to  (x != y)                # True
        Greater than  (x > y)                 # False
        Less than     (x < y)                 # True
        Greater than or equal (x >= y)         # False
        Less than or equal     (x <= y)        # True

#### Type Casting(conversion)
    Type conversion in Python means to know about the data type of the input and  converting one data type into another while programming.
    For example:
    my_name = "neha"
    print(my_name)
    print(type(my_name))

    We can check the data type in Python by using the type() function.
    name = input("Enter your name: ")
    print(name)
    print(type(name))
     It returns the type as str

    By default, if we do not use type casting, Python takes input as a string (str). That’s why we need type casting while performing operations on other data types.

 ## Day 3
  ###   String and String Methods
    Strings are sequence of character which is denoted by single double or triple quotation.Strings are immutable.
    empty string is denoted by 
     '',"",""""(it will give nothing because this is empty strings.)
        
 ### String Methods
 
    Indexing
    my-name = "neha" 
    print(my_name[0])    (1st letter)
    print(my_name[1])    (2nd letter)
    print(my_name[-1])   (last letter)
  

    .lower()
    changes to a lower letter

    .Upper()
    It changes all the word into upper letter.  

    .Strip()
    It removes the unnecessary white space from the word(i.e not from the each words after the ending of word.)

    .replace() 
    Changes one word or letter to another (We can change or replace after defining also).

     .Count()
    It counts how many times words are repeated.

    .Capitalize()
     It help to capitalize initial word only.

     .Splits() 
    It turns all the strings into list .

    .Slicing
    Slicing is the process of getting desirable position only. for an example:            

    print(my_name[0:2])   (from index 0 to 1)
    print(my_name[1:])    (from index 1 to end)
    print(my_name[:3])    (from start to index 2)
    print(my_name[:])     (whole string)
    print(my_name[::-1])  (reversed string)
    print(my_name[::2])   (every 2nd character: index 0, 2)

#### fstring
    fstring in python is formatted way of string. It simply give clear and better understanding way in output, For an example:
    
    name = "Neha"
    age = 24
    print(f"My name is {name} and I am {age} years old.")
    {Output: My name is Neha and I am 24 years old.}
    We can also add and other mathematical operations also.

    centre()
    str="Demo"
    print(str.centre(10,":"))


## Day4

## List in Python
    -> A list is a collection which is ordered and mutable (changeable/Which value can be change even after defining). 
    -> It allows duplicate value(i.e We can give same value while assigning a value to the list).
    ->  empty list is denoted by [].

#### Creating a list

    my_list = ["neha","roshni","shruti"]
    print(my_list)
    print(my_list[0])   
    print(my_list[-1])

#### List Methods:

    my_list.append(50)      
    my_list.insert(1, 15)   
    my_list.remove(20)       
    my_list.pop()            
    my_list.clear()          
    class_list = ["neha", "shruti", "Srijana", "neha", "Santosh"]

    print( class_list)                    #for all class_list
    print( len(class_list))               # To get the length of the class_list
    print( class_list.count("neha"))      #to count how many times repeated item are there in list.

    class_list.pop()                      #To remove the last and return from class_list
    print( class_list)

    class_list.reverse()#To reversed class_list
    print( class_list)

    new_students = ["Ram", "Shyam"]
    class_list.extend(new_students)       #here class_list extends the properties of new_students.

#### list slicing
    my_list = ['m', 'a', 'n', 'g', 'o']
    print (my_list)          #output: ['m', 'a', 'n', 'g', 'o']
    print(my_list[0:3])     # Output: ['m', 'a', 'n']
    print(my_list[-2:])     # Output: ['g', 'o']
    print(my_list[:-1])     # Output: ['m', 'a', 'n', 'g']
    print(my_list[::-1])    # Output: ['o', 'g', 'n', 'a', 'm']
    print(my_list[1:4])     # Output: ['a', 'n', 'g']


#### list variables
    my_var=["neha","roshni","santosh" ,"sruti"]
    print(my_var)

##### Remove list
    my_var = ["apple", "banana", "cherry"]
    my_var.remove("banana")
    print(my_var)

#### add list
    my_var = ["apple", "banana", "cherry"]
    my_var.append("orange")
    print(my_var)   

    

    ### sort list
    sort helps to change list in ascending order.

    my_var = ["apple", "banana", "cherry"]
    my_list.sort()
    print(my_list)


### Tuples
    tuples are used to store multiple item into a single variable. Tuples can be a same or different data type
    -> tuples also allow duplicate value
    -> It is a ordered collection
    -> tuples are immutable (that means it cant be change after defining), we can not change, add  or remove in tuple.
    -> It is denoted by()
    
     my_tuple=("neha","srijana", "roshni")
     print(my_list)

     #### Tuple method
     my_tuple=("neha","srijana", "roshni")
     print(len(my_tuple))

     my_tuple=("neha","srijana", "roshni")
     print(type(my_tuple))

### list vs tuple
     my_list = [1, 2, 3]
     my_tuple = (1, 2, 3)
    -> Lists can be changed or you can add, remove, or update. But tuples cannot be changed once created.

    -> Lists use square brackets like [1, 2, 3], while tuples use round brackets (1, 2, 3).

    -> Lists are a bit slower because they can change and contain more memory, but tuples are faster and use less memory.

    ->  Lists have many functions you can use, like .append() or .remove(). Tuples only have a couple, like .count() and .index().

    -> You can’t use lists as dictionary keys, but you can use tuples if they only have unchangeable items.

## Day 5 – Conditionals and Loops 
### Conditionals
    Conditionals in python is a decision making process(one way or two way)that help a program make choices.
    They check if something is True or False and then decide what to do next.
    It’s like giving the program some rules — “if this happens, do that.”

    if → checks one condition. If it’s True, that block of code runs.
    elif → means else if. It runs only if the first condition was False but this one is True.
    else → runs when all other conditions are False.

    Notes:
    Your program looks at the conditions from top to bottom and runs the first one that’s True.

#### Example 

    if condition:
    do something
    elif another_condition:
    do something else
    else:
    do this when all are false


### Logical Operators
    Logical operators help you combine multiple conditions together using and, or, or not concept.

    and → all conditions must be True.(Both condition should be true)
    or → only one condition needs to be True.(atleast one condition should be true)
    not → flips True to False, and False to True.(opposite)


### Loops
    Loops are used when we want to repeat a task multiple times without writing the same line again and again.They keep running until we tell them to stop.

    There are two main loops in Python:
    
#### for loop  
    used when you already know how many times something should repeat.
    It goes through each item in a sequence like a list, string, or range of numbers.

#### while loop 
    used when you don’t know exactly how many times to run.
    It continues running as long as the condition is True.

 ### Loop Control Statements

    Sometimes, we need to control how our loop behaves — stop it early or skip something.

#### break 
    stops the loop completely, even if not finished yet.
    (Example: you’re counting numbers, but you stop when you reach 10.)

#### continue 
    skips the current loop step and goes to the next one.
    (Example: print all numbers except 5 — when it’s 5, skip and continue.)

#### My Experience
    In my first week, I learned Python basics like variables, data types, strings, lists, tuples, conditionals, loops, and logical operators. I practiced small programs like checking even/odd numbers, FizzBuzz, word frequency, and list manipulations. I mainly used Programiz, W3Schools, and internship materials as learning resources. While coding, I faced syntax errors, indentation problems, and logic mistakes, which I solved by carefully reading error messages and practicing repeatedly.

    This week also helped me gain confidence in writing my own code. I enjoyed experimenting with loops and conditionals, seeing how small changes can affect the program output. Overall, it strengthened my problem-solving skills, logical thinking, and understanding of Python programming.
    
## Week second
## Day 6 – Functions 

    Functions are small sections of code that do a specific job.They help make  program shorter, cleaner, and easier to reuse.Instead of writing the same code many times, you can simply call the function whenever needed.

    Syntax

    def function_name(parameters):
    # code to run
    return value


### Notes

    def → used to define (create) a function.
    parameters → information or data sent into the function.
    return → gives back a result or output from the function.

    You must call the function to make it work.

### Types of Functions
    1.Built-in Functions – already provided by Python.
    Example: print(), len(), max(), type()

    2.User-defined Functions – functions that you create yourself using def.
    
#### Advantages of Using Functions
    It avoids writing the same code again and again.
    Easier to find and fix mistakes.
    Keeps big programs neat and organized.
    Lets you reuse code whenever you need it.

#### Default Arguments
    You can set a default value for a function parameter.If you don’t pass a value while calling the function, Python uses the default one automatically.

## Day 7 – Dictionaries and Sets

### Dictionaries
    A dictionary is a data structure in Python that stores information in key–value pairs.
    Each key is linked to a specific value, making it easy to find data quickly without using indexes like in lists
    Example:
    fruits = {
    "apple": 120,
     "banana": 80
    }

### Notes
    Keys must be unique.
    Values can be any data type.


### Common Methods
    dict.keys() → returns all keys.
    dict.values() → returns all values.
    dict.items() → returns all key-value pairs.
    del dict[key] → removes an item.

### Sets
    A set is a collection of unique elements that it automatically removes duplicates.
    It’s useful for tasks that involve comparing or combining groups of items.

    Example:
    numbers = {1, 2, 2, 3, 4}
     Output: {1, 2, 3, 4}

### Notes
    Sets are unordered → no index positions.
    Used for mathematical operations like union, intersection, and difference. 

## Day 9 – Nested Loops and Logic 

### Nested Loops
    A nested loop means having one loop inside another loop.
    It is used when we need to repeat a set of actions multiple times within another repetition.
    In simple terms, the outer loop runs first, and for each turn of the outer loop, the inner loop runs completely.
    Nested loops are very helpful for creating patterns, tables, or working with multi-level data like lists inside lists.

    Syntax

    for i in range(x):        
    for j in range(y):    
        # code to repeat

    Example

    for i in range(3):       # Outer loop
    for j in range(2):   # Inner loop
        print(i, j)


 #### My experience
    During Days 6–9, I learned functions, dictionaries, sets, and nested loops in Python. Functions help make code shorter, cleaner, and reusable, and I practiced creating user-defined functions with parameters, return values, and default arguments. I also learned about dictionaries, which store key–value pairs, and sets, which store unique elements and are useful for operations like union or intersection. 

## Day 11 – List Comprehension and Lambda Functions

### List Comprehension

    List comprehension is a simple and short way to make new lists in Python.
    Normally, we use a for loop to create lists, but list comprehension lets us do it in a single line.


    Example 1 
    numbers = [1, 2, 3, 4, 5]
    squares = []
    for n in numbers:
        squares.append(n ** 2)
        print(squares)

    Example 2 (Using list comprehension)
    numbers = [1, 2, 3, 4, 5]
    squares = [n ** 2 for n in numbers]
    print(squares)
    It means → for every item in the list, do something and create a new list.


    We can also add a condition:
    even = [n for n in numbers if n % 2 == 0]
    print(even)


    Lambda Functions

    A lambda is a small, one-line function that does not need a name.
    We mostly use it when we need a simple function for a short task.

    Example
    add = lambda a, b: a + b
    print(add(3, 5))

    Output: 8

    We can also use lambda with map() and filter():

    numbers = [1, 2, 3, 4, 5]
    squared = list(map(lambda x: x ** 2, numbers))
    print(squared)

    odd = list(filter(lambda x: x % 2 != 0, numbers))
    print(odd)

## Day 12 – File Handling
    
    File handling in Python is used to read, write, and store information permanently in a file.
    It helps us save data so that it can be used even after the program is closed.

    We use the built-in open() function to open files.

    Common Modes
    'r' – Read  
    'w' – Write (writes)  
    'a' – Append (adds new data)  


    We mostly use with open() because it closes the file automatically after use.

    Example  (Writing to a file)
    with open("note.txt", "w") as file:
    file.write("This is my first note.")
    print("Data saved to note.txt")

    Example  (Reading a file)
    with open("note.txt", "r") as file:
    print(file.read())

    Example (Counting lines in a file)
    with open("note.txt", "r") as file:
    lines = file.readlines()
    print("Total lines:", len(lines))

## Day 13 – Error Handling

    Error handling helps us control what happens when something goes wrong in a program.
    For example, if a user divides by zero or tries to open a missing file, we can show a friendly message instead of crashing the program.

    We use try, except, and finally to handle errors.


    try:
        # risky code
    except ErrorName:
        # what to do if error happens
    finally:
        # always runs at the end

    Example  (Division by zero)
    try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    print(a / b)
    
    except ZeroDivisionError:
    print("You cannot divide by zero!")

    finally:
    print("Program complete.")


## Day 14 – Basic Modules and Packages

    Modules are Python files that contain useful code that we can reuse in other programs.
    Instead of writing everything from scratch, we can just import them.

    Types

    Built-in modules – already available in Python (like math, random, datetime).
    decimal,math,random -> modules in python => standard library

    import random
    x = ['a','b','c','d','e']
    print(random.choice(x)) # kunai euta random va;ue choose garna milxa

    import math
    print(math.pi)

    print(math.sqrt(4))

    print(math.cos(math.pi))# cos (pi) = -1

    print(math.exp(10))

    print(math.log10(1000)) # log10 = 3

    print(math.sinh(1))

    print(math.factorial(6))

    import datetime
    print("Current time:", datetime.datetime.now())


## Day 15 – Mini Project: File Logger Utility

    This small project saves whatever note the user types along with the current time.
    It combines file handling and the datetime module.

    Example
    from datetime import datetime

    def log_note():
        note = input("Enter your note: ")
        with open("notes.txt", "a") as file:
            time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"[{time}] {note}\n")
        print("Note saved successfully!")

    log_note()


    When you run this, it will create a file named notes.txt and store your notes with timestamps.

## Day 16 – Recursion and More Functions

### Recursion

    Recursion means a function calling itself again and again until it reaches a stopping point.
    It’s used in problems like finding factorials or Fibonacci numbers.

    Example
    def countdown(n):
        if n == 0:
            print("Done!")
        else:
            print(n)
            countdown(n - 1)

    countdown(5)


## Day 17 – Introduction to Object-Oriented Programming (OOP)

    OOP is a style of programming where we group related code together into classes and objects.
    It helps make large programs more organized and reusable.

    Class → a blueprint (like a plan for creating an object).

    Object → a real thing created from the class.

    Constructor → a special function called __init__ that runs automatically when we create an object.

    Example
    class Car:
        def __init__(self, brand, speed):
            self.brand = brand
            self.speed = speed

    def start(self):
        print(f"{self.brand} is starting...")

    def stop(self):
        print(f"{self.brand} stopped.")

    my_car = Car("Toyota", 120)
    my_car.start()
    my_car.stop()

## Day 18 – Practice and Revision

    (Saving quiz score to a file)
    from datetime import datetime

    score = 8
    with open("quiz_score.txt", "a") as file:
        file.write(f"Score: {score}/10 - {datetime.now()}\n")

    print("Quiz score saved successfully!")

    Example (Using all concepts together)
    def greet(name):
        return f"Hello {name}!"

    names = ["Neha", "Roshni", "Shruti"]
    messages = [greet(name) for name in names]

    for msg in messages:
        print(msg)

### My Experience in Week 3

    In my third week, I learned intermediate Python topics like list comprehension, lambda functions, file handling, error handling, modules, recursion, and OOP.
    These topics helped me write cleaner and more powerful code.
    I practiced saving data to files, handling errors safely, and organizing code into classes.
    I found OOP very interesting because it works like real-life examples — objects with their own data and actions.
    This week made me feel more confident to work on small projects and start writing my own scripts using functions and files.

   
