import random

print("\tNUMBER GUESSING GAME")
print("I am thinking of a number between 1 and 10.")
number = random.randint(1, 10)
ch=2 # Number of chances
print("You have 3 Chances to guess")
gc=0 # Guess count
while ch > 0:
    guess = int(input("Enter your guess: "))
    gc += 1
    if guess < number:
        print("Your guess is too low.")
    elif guess > number:
        print("Your guess is too high.")
    else:
        print(f"Congratulations! You guessed the number {number} in {gc} tries.")
        break
    ch -= 1
    if ch == 0:
        print(f"Sorry, you've run out of chances. The number was {number}.")
    else:
        print(f"You have {ch} chances left.")