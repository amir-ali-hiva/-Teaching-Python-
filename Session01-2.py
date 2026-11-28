number1 = float(input("Number1: "))
operator = input("Operator: ")
number2 = float(input("Number2: "))
equation = f"{number1} {operator} {number2}"
result = eval(f"{number1} {operator} {number2}")
print(f"{equation} = {result}")
