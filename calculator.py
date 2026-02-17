#Simple Calculator
num1=int(input("Enter the num1:"))
num2=int(input("Enter the num2:"))
while True:
 operator=input("Enter an operator:")
 match operator:
    case "+":
             print(f"Addition Value:{num1+num2}")
    case"-":
             print(f"Subtraction Value:{num1-num2}")
    case"*":
             print(f"Multiplication Value:{num1*num2}")
    case"/":
             print(f"Division Value:{num1/num2}")
    case _:
          print("Invalid Operator")
          break
print("\n Program Ended")