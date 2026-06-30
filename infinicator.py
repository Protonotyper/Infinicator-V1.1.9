#INFINICATOR V1.1.9
  
print("Welcome to INFINICATOR 2000 V1.1.1.9(type anything other than + - * /stop)")#unit converter added

choice = input("We have 3 options: geometry or calculator or unit converter (type a for geometry, b for calculator and c for unit conversion): ")

if choice == "a":
    geometry = input("Would you like to do perimeter or area calculations (a for perimeter and b for area): ")

    if geometry == "b":
      b=input("Do you want to do for rectangle (b) or for circle(a) or for square(c) :")
      if b== "a":
       a = float(input("Enter the radius of your circle: "))
       print("The circle's area is:", 3.14 * a**2)
      elif b=="b":
        a= float(input("Enter the length of your rectangle:"))
        c= float(input("Enter the breadth of your rectangle:"))
        print("the rectangle's area =",a * c)
      elif b=="c":
        a= float(input("Enter the length of the side of your square:"))
        print("the square's area =",a*a)
      else:
        print("Invalid")

    elif geometry == "a":
      b=input("Do you want to do for rectangle (b) or for circle(a) or for square(c):")
      if b== "a":
       a = float(input("Enter the radius of your circle: "))
       print("The circle's perimeter is:", 2 * 3.14 * a)
      elif b== "b":
        a= float(input("Enter the length of your rectangle:"))
        c= float(input("Enter the breadth of your rectangle:"))
        print("The perimeter of your rectangle is:",2*(c+a))
      elif b== "c":
        a= float(input("Enter the lenght of the side of your square:"))
        print("The perimeter of your square is:",4*a)
      else:
        print("Invalid")
      

elif choice=="b":
    result = float(input("Start Value (do not enter anything other than int or float): "))

    while True:
        operation = input("Operation [+ - * / **]: ")

        if operation not in ["+", "*", "/", "-", "**"]:
            print("Final Result =", result)
            break

        value = float(input("Next value (do not enter anything apart from int and float): "))

        if operation == "*":
            result *= value

        elif operation == "/" and value == 0:
            print("Not possible")
            break

        elif operation == "/":
            result /= value

        elif operation == "+":
            result += value

        elif operation == "-":
            result -= value

        elif operation == "**":
            if value > 1000:
                print("Warning: this may cause major slowdown or crash")

            result **= value
        else:
         print("Invalid")

        print("Current result:", result)

elif choice=="c":
  choice_2=input("choose a unit to convert\ncm-->inches(a)\ncm-->foot(b)\ncm-->metre(c)\nm-->km(d)\n:")
  if choice_2=="a":
    a=float(input("enter value to be converted:"))
    print("Your value in inches=",str(a/2.54)+" inches")
  elif choice_2=="b":
    a=float(input("enter value to be converted:"))
    print("Your value in foot=",str(a/30.48)+" feet")
  elif choice_2=="c":
    a=float(input("enter value to be converted:"))
    print("your value in metres=",str(a/100)+" metres")
  elif choice_2=="d":
    a=float(input("enter value to be converted:"))
    print("your value in  kilometers=",str(a/1000)+" kilometers")
  else:
    print("Invalid")
