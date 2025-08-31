list1=["rock","paper","scissors"]
a=int(input("Enter your Choice 1=rock,2=paper,3=scissors:\n"))
import random
b=random.randint(1,4)
if a==1:
    print("Your choice is ✊")
elif a==2:
    print("Your choice is 🤚")
else:
    print("Your choice is ✌️")
print("\n\n\n")
if b==1:
    print("Computer choice is ✊")
elif b==2:
    print("Computer choice is 🤚")
else:
    print("Computer choice is ✌️")
if (a==1 and b==3)or(a==3 and b==2)or(a==2 and b==1):
    print("\nYou Win")
else:
    print("\nYou lose")
