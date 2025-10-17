# Simple Contact Book
contacts = {} 

while True:
    print("\nChoose an option:")
    print("1 - Add Contact")
    print("2 - View All Contacts")
    print("3 - Search Contact")
    print("4 - Exit")

    option = input("Enter your choice: ")
    
    if option == "1":
        name = input("Enter name: ")
        phone = input("Enter number: ")
        contacts[name] = phone
        print(f"{name} added success!")
    
    elif option == "2":
        if contacts:  
            print("\nAll Contacts:")
            for n, p in contacts.items():
                print(n, ":", p)
        else:
            print("No contacts found.")
    
    elif option == "3":
        name = input("Enter name to search: ")
        if name in contacts:
            print(name, ":", contacts[name])
        else:
            print(f"{name} not found in contacts.")

   
    elif option == "4":
        print("Exiting Contact Book...")
        break

  
    else:
        print("Invalid choice! Please try again.")
