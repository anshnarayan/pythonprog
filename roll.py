import random 

while True:
    a = input("Roll the dice? (Y/S): ").lower()
    if a == "y":
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        print(f"({die1},{die2})")
    elif a == "n" :
        print("Thankyou for playing")
        break 
    else:
        print("INVALID CHOICE") #ANSH

