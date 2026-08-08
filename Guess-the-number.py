#"THE PERFECT GUESS"
import random
n = random.randint(1,100)
a = -1
guesses = 0
max_attempts = 15

while(a != n and guesses < max_attempts):
    a = int(input("Guess the number:"))
    guesses+=1
    if(a> n):
        print ("Lower number please:")
        
    elif(a<n):
        print ("Higher number please")

    if(a != n):  # only show if not guessed correctly
        remaining = max_attempts - guesses
        print(f"Remaining attempts: {remaining}")
        

if(a == n):
    print(f"The correct guess is {n}")
    print(f"You guessed the number in {guesses} attempts")
else:
    print("Sorry, you have used all 15 attempts")
    print(f"The correct number was {n}")