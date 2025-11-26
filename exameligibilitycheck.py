medical_cause=input("Is there medical cause 'Y' OR 'N':")
atten=int(input("Please enter attendance:"))

if(medical_cause=='Y'):
    print("You are allowed.")
else:
    if(atten>=75):
        print("You are allowed.")
    else:
        print("You are not allowed.")