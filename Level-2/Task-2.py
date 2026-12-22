import random

start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

number = random.randint(start, end)

print(f"\nI have chosen a number between {start} and {end}.")

while True:
    guess = int(input("Enter your guess: "))

    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the correct number.")
        break