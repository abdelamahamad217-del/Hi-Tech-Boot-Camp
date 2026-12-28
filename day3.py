
print("BMI Calculator with there Categories")
height= float(input("enter your height in m: "))
weight= float(input("enter your weight in kg: "))
bmi = round(weight / height **2)

if bmi < 18.5:
    print("They are underweight")
elif bmi > 18.5 and bmi < 25:
    print("they have normal wait")

elif bmi > 25 and bmi < 30:
    print("they are overweight")

elif bmi >30 and bmi < 35:
    print("they are obese")
else:
    print("Clinically obese")


    # odd even

    number = int(input("Enter a number"))
if number%2==0:
    print("the number is even")
else:
    print("the number is odd")


    # login form
    
username = input("Enter username")
password = input("enter password: ")

if username == "ghazi" and  password == "1234":
    print("Login successfully")
else:
    print("invalid username or password")


#positive negative
number = int(input("Enter a number"))
if number > 0:
    print("the number is positive")
elif number== 0 :
    print(" zero")
else:
    print("Negative")


