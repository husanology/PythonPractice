import random

low = int(input())
high = int(input())


options = ("rock", "paper", "scissors")


cards = ["2","3","4","5","6","7","8","9","10","J","Q","K","A"]
random.shuffle(cards)

number = random.randint(low,high) #generate a random number

option = random.choice(options)

print(option)
print(number)
print(cards)

l = 1
h = 100
guesses = 0
number = random.randint(l,h)

while True:
    guess = int(input(f"Enter a number between {l} - {h}: "))
    guesses += 1

    if guess < number:
        print(f"{guess} is too low")
    elif guess > number:
        print(f"{guess} is too high")
    else:
        print(f"{guess} is correct!")
        break
print(f"This round took you {guesses} guesses.")

