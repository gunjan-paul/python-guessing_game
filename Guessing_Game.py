import random 
repeat = True
while repeat == True:
    secret_num = random.randint(1,100)
    guess = int(input("Guess a number between 1 and 100: "))
    num_of_guesses = 1
    while guess != secret_num:
        guess = int(input("No, try again: "))
        num_of_guesses = num_of_guesses + 1
    print(f"Congrats, you got it correct in {num_of_guesses} guesses!")
    repeat = input("Would you like to play again? ").strip().lower()
    while repeat not in [True, False, "yes", "yep", "sure", "no", "nope"]:
        repeat = input("yes or no ")
    if repeat in ["yes", "yep", "sure"]:
        repeat = True
    elif repeat in ["no", "nope"]:
        repeat = False
if repeat == False:
    print("OK, goodbye.")