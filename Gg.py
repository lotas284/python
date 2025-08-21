import random

def guess_number():
    secret_number = random.randint(1, 100)
    attempts = 0
    print("Guess the number (1-100)!")

    while True:
        guess = int(input("Your guess:"))
        attempts += 1
        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"Correct! You got it in {attempts} attempts.")
            break 
       
guess_number()
        
