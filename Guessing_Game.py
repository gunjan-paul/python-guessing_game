import random 
secret_num = random.randint(1,100)
guess = int(input("Guess a number between 1 and 100: "))
while guess != secret_num:
    guess = int(input("No, try again: "))
print("Congrats, you got it correct!")