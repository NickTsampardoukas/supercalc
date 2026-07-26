print("Hello user!")
import math

def temperature():
    while True:
        while True:
            unit = input("What's the unit of measurement (C or F)?: ").upper()
            if unit in("C", "F"):
                break
            print("Invalid unit, please try again")
        if unit == "C":
            celsius = float(input("What's the value of the temperature in Celsius?: "))
            calc1 = (celsius * 1.8) + 32
            print(f"The temperature in Fahrenheit is {calc1:.2f}")
        else:
            fahrenheit = float(input("What's the value of the temperature in Fahrenheit?: "))
            calc2 = (fahrenheit - 32) / 1.8
            print(f"The temperature in Celsius is {calc2:.2f}")
        cont = input("Would you like to continue? (Y/N): ").upper()
        while cont!= "Y" and cont!= "N":
            print("Invalid, try again!")
            cont = input("Would you like to continue? (Y/N): ").upper()
        if cont == "N":
            print("Thank you for using the app!")
            break

def calculator():
    while True:
        while True:
            operator = input("Please choose an operator (*,+,-,/): ")
            if operator in ("*", "+", "-", "/"):
                break
            print("Please choose a valid operator!")       
        num1 = float(input("Please choose the 1st number: "))
        num2 = float(input("Please choose the 2nd number: "))
        while num2 == 0 and operator == "/":
            print("The second number while performing division can't be zero, register another number!")
            num2 = float(input("Please choose the 2nd number: "))        
        if operator == "*":
            print(num1 * num2)
        elif operator == "+":
            print(num1 + num2)
        elif operator == "-":
            print(num1 - num2)
        elif operator == "/":
                print(num1 / num2)
        cont = input("Continue? (Y/N): ").upper()
        while cont not in ("Y", "N"):
            print("Please choose one option!")
            cont = input("Continue? (Y/N): ").upper()
        if cont == "N":
            print("Thank you for using the program!")
            break

def area():
    while True:  
        while True:
            shape = input("What's the shape? (square, rectangle, triangle, parallelogram, trapezoid or circle): ").lower()
            if shape in ("square", "rectangle", "triangle", "parallelogram", "trapezoid" , "circle"):
                break
            print("Invalid shape, try again!")        
        if shape == "square":
            a = float(input("What's the value of A side?: "))
            calc = a**2
            print(f"The area of the square is {calc:.4f}")
        elif shape == "rectangle":
            l = float(input("What's the value of the length?: "))
            w = float(input("What's the value of the width?: "))
            calc = w * l
            print(f"The area of the rectangle is {calc:.4f}")
        elif shape == "triangle":
            b = float(input("What's the value of the base?: "))
            h = float(input("What's the value of the height?: "))
            calc = 0.5 * b * h
            print(f"The area of the triangle is {calc:.4f}")
        elif shape == "parallelogram":
            b = float(input("What's the value of the base?: "))
            h = float(input("What's the value of the height?: "))
            calc = b * h
            print(f"The area of the parallelogram is {calc:.4f}")
        elif shape == "trapezoid":
            a = float(input("What's the value of the a parallel side?: "))
            b = float(input("What's the value of the b parallel side?: "))
            h = float(input("What's the value of the height?: "))
            calc = 0.5 * (a + b) * h
            print(f"The area of the trapezoid is {calc:.4f}")
        elif shape == "circle":
            r = float(input("What's the value of the radius: "))
            calc = math.pi * (r**2)
            print(f"The area of the circle is {calc:.4f}")
        cont = input("Would you like to continue? (Y/N): ").upper()
        while cont not in ("Y", "N"):
            print("Invalid, try again!")
            cont = input("Would you like to continue? (Y/N): ").upper()
        if cont == "N":
            print("Thank you for using the app!")
            break

def volume():
    while True:
        while True:
            shape = input("What's the shape? (cube, cylinder, sphere, cone):" ).lower()
            if shape in ("cube", "cylinder", "sphere", "cone"):
                break
            print("Invalid shape, try again!")
        if shape == "cube":
            a = float(input("What's the value of A side?: "))
            calc = a ** 3 
            print(f"The volume of the cube is {calc:.4f}")
        elif shape == "cylinder":
            h = float(input("What's the value of height?: "))
            r = float(input("What's the value of radius?: ")) 
            calc = math.pi * h * r**2 
            print(f"The volume of the cylinder is {calc:.4f}")
        elif shape == "sphere":
            r = float(input("What's the value of radius?: "))
            calc =  4/3 * math.pi * r**3
            print(f"The volume of the sphere is {calc:.4f}")
        elif shape == "cone":
            h = float(input("What's the value of height?: "))
            r = float(input("What's the value of radius?: "))
            calc = 1/3 * math.pi * h * r**2
            print(f"The volume of the cone is {calc:.4f}") 
        cont = input("Continue? (Y/N): ").upper()
        while cont not in ("Y", "N"):
            print("Please choose one option!")
            cont = input("Continue? (Y/N): ").upper()
        if cont == "N":
            print("Thank you for using the program!")
            break

def weight():
    while True:
        while True:
            weight = input("What weight system would you like to choose? (kg or lbs): ").lower()
            if weight in ("kg", "lbs"):
                break
            print("Error, please select a valid weight system!")
        if weight == "kg":
            kilograms = float(input("What's the weight in kg?: "))
            calc = (kilograms * 2.2046)
            print(f"The selected weight ({kilograms}) in kilograms is {calc:.4f} in pounds")
        elif weight == "lbs":
            pounds = float(input("What's the weight in pounds?: "))
            calc = (pounds / 2.2046)
            print(f"The selected weight ({pounds}) in pounds is {calc:.4f} in kilograms")
        cont = input("Continue? (Y/N): ").upper()
        while cont not in ("Y", "N"):
            print("Please choose a valid option!")     
            cont = input("Continue? (Y/N): ").upper()
        if cont == "N":
            print("Thank you for using the program!")
            break

while True:
    while True:
        options = input("What feature do you like to use? (temperature, calculator, area, volume, weight or quit): ").lower()
        if options in ("temperature", "calculator", "area", "volume", "weight", "quit"):
            break
        print("Invalid option, try again")
    if options == "temperature":
        temperature()
    elif options == "calculator":
        calculator()
    elif options == "area":
        area()
    elif options == "volume":
        volume()
    elif options == "weight":
        weight()
    else:
        print("Goodbye!")
        break