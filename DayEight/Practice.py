
import random # for random function

secret = random.randint(1, 10)
tries = 0

while True:
    guess = int(input("Guess a number (1–10): "))  # Ask the player
    tries += 1
   
    if guess == secret:
        print(f"You guessed it in {tries} tries.")
        break   
    elif guess < secret:
        print("Try again.")
    else:
        print("You are wrong !!!")
