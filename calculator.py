def add(num1,num2):
    return num1+num2
def sub(num1,num2):
    return num1-num2
def mul(num1,num2):
    return num1*num2
def divide(num1,num2):
    if(num2 ==0):
        return"error:division by 0 is not defined"
    return num1/num2
def average(num1,num2):
    return (num1+num2)/2

print("please select a operation")
print("1. addition" )
print("2. subtraction")
print("3. multiplication")
print("4. division")
print("5. average")

select = int(input("select an operation from 1,2,3,4 and 5: "))

number1=int(input('enter no. 1st:'))
number2=int(input('enter no. 2nd:'))

if select==1:
    print(number1, "+", number2 ,"=" ,add(number1,number2))
elif select==2:
    print(number1, "-", number2 ,"=" ,sub(number1,number2))
elif select==3:
    print(number1, "*", number2 ,"=" ,mul(number1,number2))
elif select==4:
    print(number1, "/", number2 ,"=" ,divide(number1,number2))
elif select==5:
    print(number1, "avg", number2 ,"=" ,average(number1,number2))
else :
    print("invalid choice")