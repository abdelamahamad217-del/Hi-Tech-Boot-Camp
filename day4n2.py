import random

secret_number = random.randint(1,10)
guess = 0

while guess!= secret_number:
    guess = int(input("Guess a number bn 1 and 10: "))
    if guess < secret_number:
     print("too low")

    elif guess > secret_number:
     print("too high")

    else:
     print("Congra! you guessed correctly")
   

