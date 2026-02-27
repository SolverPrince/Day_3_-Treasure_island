print("Welcome to the python BMI calculator".title())

weight=float(input("Enter your weight in Kgs\n"))
height=float(input("Enter your height in meters\n"))
bmi_calculations= round(weight/(height*height),2)

if bmi_calculations<= 18.5:
    print("Under weight")
    print(bmi_calculations)
elif bmi_calculations> 18.5 and bmi_calculations<=24.9:
    print("Normal weight")
    print(bmi_calculations)
elif bmi_calculations> 24.9 and bmi_calculations<=29.9:
    print("over weight")
    print(bmi_calculations)
else:
    print("obese")
    print(bmi_calculations)