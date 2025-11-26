print("Select your ride:")
print("1.bike")
print("2.car")
choice1=int(input("Please enter your choice:"))
if(choice1==1):
    print("what type of bike?")
    print("1.hyperbike")
    print("2.scooty")
    choice2= int(input("Please enter your choice:"))
    if(choice2==1):
        print("You have selected hyperbike.")
    else:
        print("You have selected scooty.")
elif(choice1==2):
    print("what type of car?")
    print("1.sedan")
    print("2.XUV")
    choice3=int(input("Please enter your choice:"))
    if(choice3==1):
        print("You have selected sedan.")
    else:
        print("You have selected XUV.")
else:
    print("Wrong choice!")



