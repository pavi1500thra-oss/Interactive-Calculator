print("================================")
print("       MY CALCULATOR")
print("================================")
print("=" * 40)
print("       MY INTERACTIVE CALCULATOR")
print("       Calculator & Unit Converter")
print("=" * 40)
print("Welcome! Let's start calculating.")
#input validation
def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number

        except ValueError:
            print("Invalid input! Please enter a valid number.")
# Function to convert kilometres into miles
def km_to_miles(km):
    miles = km * 0.621371
    return miles
# Function to convert Celsius into Fahrenheit
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit
# Function to convert kilograms into pounds
def kg_to_pounds(kg):
    pounds = kg * 2.20462
    return pounds
# Store calculation history
history = []

while True:
    print("\n" + "=" * 40)
    print("           MAIN MENU")
    print("=" * 40)
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Convert kilometers to miles")
    print("6. Convert Celsius to Fahrenheit")
    print("7. Convert kilograms to pounds")
    print("8. View Calculation History")
    print("9. Clear Calculation History")
    print("10. Quit")
    print("=" * 40)
    #user choice 
    CHOICE=int(input("enter your choice (1-10):"))
    #input validation for choice
    if CHOICE not in [1,2,3,4,5,6,7,8,9,10]:
        print("Invalid choice! Please enter a number between 1 and 10.")
        continue
   
    #KILOMETER TO MILES CONVERSION
    if CHOICE == 5:
        km = read_number("Enter distance in kilometres: ")
        result = km_to_miles(km)
        print("Distance in miles:", round(result, 2))
    #CELSIUS TO FAHRENHEIT CONVERSION
    elif CHOICE == 6:
        celsius = read_number("Enter temperature in Celsius: ")
        result = celsius_to_fahrenheit(celsius)
        print("Temperature in Fahrenheit:", round(result, 2))
    #KILOGRAMS TO POUNDS CONVERSION
    elif CHOICE == 7:
        kg = read_number("Enter weight in kilograms: ")
        result = kg_to_pounds(kg)
        print("Weight in pounds:", round(result, 2))
    #VIEW CALCULATION HISTORY
    elif CHOICE == 8:
            print("Calculation History:")
            for entry in history:
                print(entry)
    #CLEAR CALCULATION HISTORY
    elif CHOICE == 9:
        history.clear()
        print("Calculation history cleared.")
    #QUIT CONDITION
    elif CHOICE == 10:
        print("Thank you for using My Calculator!")
        print("Goodbye!")
        break
    elif CHOICE in (1, 2, 3, 4):
        # getting user input for the first number
        num1 = read_number("Enter first number: ")
        # getting user input for the second number
        num2 = read_number("Enter second number: ")
        if CHOICE==1:
            #ADDITION
            addition=num1+num2
            # displaying the result of addition
            print("ADDITION RESULT:",addition)
            history.append(f"{num1} + {num2} = {addition}")
        elif CHOICE==2:
            #SUBTRACTION
            subtraction=num1-num2
            # displaying the result of subtraction
            print("SUBTRACTION RESULT:",subtraction)
            history.append(f"{num1} - {num2} = {subtraction}")
        elif CHOICE==3:
            #MULTIPLICATION
            multiplication=num1*num2
            # displaying the result of multiplication
            print("MULTIPLICATION RESULT:",multiplication)
            history.append(f"{num1} * {num2} = {multiplication}")
        elif CHOICE==4:
            #DIVISION
            #CONDITION CHECKING FOR DIVISION BY ZERO
            if num2!=0:
                division=num1/num2
                # displaying the result of division
                print("DIVISION RESULT:",division)
                history.append(f"{num1} / {num2} = {division}")
            else:
                print("Error: Division by zero is not allowed.")
    else:
        print("Invalid choice. Please select a valid option (1-10).")
