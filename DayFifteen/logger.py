from datetime import datetime

note = input("Enter your note: ")
with open("notes.txt", "a") as f:
    f.write(f"[{datetime.now()}] {note}\n")
print("Note saved successfully!")
