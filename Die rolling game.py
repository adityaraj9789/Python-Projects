import random
print("\t🎲DIE ROLLING GAME🎲")
while True:
    try:
        sides = int(input("Enter the number of sides on the die (6, 10, 20, etc.): "))
        if sides <= 0:
            print("Please enter a positive integer for the number of sides.")
            continue
        roll = random.randint(1, sides)
        print(f"You rolled a {roll} on a {sides}-sided die.")
    except ValueError:
        print("Invalid input. Please enter a valid integer for the number of sides.")
    
    play_again = input("Do you want to roll again? (yes/no): ").strip().lower()
    if play_again != 'yes':
        print("Thanks for playing! 🎲")
        break