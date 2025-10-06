#A number that is randomly selected by the computer will guess by the user, also check the number of attempt

from random import randint

number = randint(1, 100)
a = -1
guess = 1

while(a != number):
    a = int(input("Enter the number:  "))
    if a>number:
        print("lower number please")
        guess+=1

    elif a<number:
        print("higher number please")
        guess+=1

print(f"you have correct the number {number} in {guess} guesses")