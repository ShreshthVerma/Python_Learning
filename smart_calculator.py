def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "Error: Division by zero"
    else:
        return a/b
def power(a,b):
    return a**b
while True:
    number1=float(input("Enter First Number: "))
    number2=float(input("Enter Second Number: "))
    print("Possible Choices\n1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Power\6.Exit")
    choice=int(input("Enter Choice(1-6): "))     
    if choice==6:
        break
    if choice not in (1,2,3,4,5):
        print("Invalid Choice")
        continue
    match choice:
        case 1:
            sum=add(number1,number2)
            print("Sum of both number is ",sum)
        case 2:
            diff=sub(number1,number2)
            print("Difference between both number is ",diff)
        case 3:
            pro=mul(number1,number2)
            print("Product of two numbers is ",pro)
        case 4:
            quo=div(number1,number2)
            print("Value after diving a by b is ",quo)
        case 5:
            pov=pow(number1,number2)
            print("value of a^b is ",pov)