# import math


def main_menu():
    print("\n============================")
    print("         Calculator         ")
    print("============================")
    print("1. Basic Calculator")
    print("2. Scientific Calculator")
    print("3. Statistics")
    print("4. Number System")
    print("5. Algebra & Equations")
    print("6. Matrix Calculator")
    print("7. Unit Converter")
    print("8. Geometry")
    print("9. Financial Math")

main_menu()
main_menu_input = int(input("Select an option: "))


def basic_calculator():
    print("\n===== Basic Calculator =====")
    print("\n1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (x)")
    print("4. Division (÷)")
    print("5. Percentage (%)")
    print("6. Modulus (%)")
    print("7. Power (xʸ)")
    print("8. Square Root (√)")
    print("9. Cube Root (∛)")
    print("10. Reciprocal (1/x)")
    print("11. Absolute Value")
    print("12. Remainder")
    print("0. Back")

def scientific_calculator():
    print("1. Trigonometry")
    print("2. Logarithmic Functions")
    print("3. Exponential Functions")
    print("4. Factorial & Combinatorics")
    print("5. Mathematical Constants")
    print("6. Rounding & Precision")

if main_menu_input == 1:
    while(True):
        basic_calculator()
        basic_calculator_input = int(input("Select an option: "))
        
        if basic_calculator_input == 1:
            num_1 = int(input("Enter first number: "))
            num_2 = int(input("Enter second number: "))
            print(f"Result: {num_1 + num_2}")
        
        elif basic_calculator_input == 0:
            main_menu()
        
        else:
            print("Invalid Input!")
        

elif main_menu_input == 2:
    scientific_calculator()



else:
    print("dfghjk")
