# GUESS NUMBER IN BETWEEN 1 TO 15 

print("WELCOME! to the number guessing game you havae to guess a number in between 1 to 15")
num = int(input("enter your number that you guess : "))
import random
guess = random.randint(1,15)

if num == guess:
    print("CONGRATULATIONS! YOU GUESSED IT! :-)")
else :
    print("OOOOO! better luck next time :-( right number was : " , guess)

