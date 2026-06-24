
import random
n= random.randint(1,100)
a=-1
guess=1
while (a!=n):
    
    a=int(input("Enter the guess number:  "))
    guess+=1
    if (a>n):
        print("Lower number please!")
        
    elif(a<n):
        print("Higher number please!")
        


print(f"Congratulation!!🥳🥳 You guessed the number {n} in {guess} attempts. Take lots of wishes from peu. 🎆🎆🎆")  
