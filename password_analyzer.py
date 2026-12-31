def check_password(pwd):
    has_upper=False
    has_lower=False
    has_space=False
    has_digit=False
    has_specialchar=False
    for char in pwd:
        if char.isupper()== True:
            has_upper=True
        elif char.isdigit()==True:
            has_digit=True
        elif char.islower()==True:
            has_lower=True
        elif char==" ":
            has_space=True 
        elif not char.isalnum()==True:
            has_specialchar=True
   

    score=0
    if len(pwd)>=8:
        score+=1
    else:
        print("Your password has less than 8 characters")
    if has_upper==True:
        score+=1
    else:
        print("Your password doesnt contain an uppercase letter")
    if has_lower==True:
        score+=1
    else:
        print("Your password doesnt contain a lowercase letter")
    if has_digit==True:
        score+=1
    else:
        print("Your password doesnt contain a digit")      
    if has_specialchar==True:
        score+=1
    else:
        print("Your password doesnt contain a special character") 
    if has_space==True:
        print("Your password contain space")
    else:
        score+=1
    if  0<=score<=2:
        print("Your Password is weak")
    elif 2<score<=4:
        print("Your Password is medium strong")
    else:
        print("Your password is strong")
    return score
pwd=input("Enter Password: ")
a=check_password(pwd)
print(a)                 

