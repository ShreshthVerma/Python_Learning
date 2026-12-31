user_name=input("Enter your name: ")
current_hour=int(input("Enter the current hour(0-23): "))
a=user_name.strip().title()
if(current_hour<12 and current_hour>=5):
    print("Good Morning Mr.",a)
elif(current_hour>=12 and current_hour<16):
    print("Good Afternoon Mr.",a)
elif(current_hour>=16 and current_hour<20):
    print("Good Evening Mr.",a)
elif(current_hour>=20 and current_hour<24):
    print("Good Night Mr.",a)
elif(current_hour>=0 and current_hour<5):
    print("Soja Bhadwe",a)
else:
    print("Invalid Hour")

    