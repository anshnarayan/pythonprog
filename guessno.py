import random

guess_number=random.randint(1,100)
while True:
    try:
        guess= int(input ("guess the number between 1 and 100: "))

        if guess < guess_number:
            print("Too low! ")
        elif guess > guess_number:
            print("Too High")
        else:
            print("Congratulations! You Guessed the number.")
            break  
    except ValueError:
        print("Please enter a valid number")

