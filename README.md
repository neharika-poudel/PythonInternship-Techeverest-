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

    
