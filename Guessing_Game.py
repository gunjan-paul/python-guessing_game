import random 
repeat = True
while repeat == True:
    while True:
        num_of_guesses = 1
        try:
            secret_num = random.randint(1,100)
            guess = int(input("Guess a number between 1 and 100: "))
            while guess != secret_num:
                if guess < 1 or guess > 100:
                    print("Must enter an integer between 1 and 100")
                    guess = int(input("No, try again: "))
                    continue
                guess = int(input("No, try again: "))
                num_of_guesses += 1
                if num_of_guesses >= 5:
                    if secret_num > guess:
                        print("Hint: The number is higher")
                    elif secret_num < guess:
                        print("Hint: The number is lower")
            break
        except ValueError:
            print("Must enter an integer between 1 and 100")
    print(f"Congrats, you got it correct in {num_of_guesses} guesses!")
    repeat = input("Would you like to play again? ").strip().lower()
    while repeat not in [ "yes", "yep", "sure", "no", "nope"]:
        repeat = input("yes or no ").strip().lower()
    if repeat in ["yes", "yep", "sure"]:
        repeat = True
    elif repeat in ["no", "nope"]:
        repeat = False
if repeat == False:
    print("OK, goodbye.")