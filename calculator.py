num1=float(input("Enter the number : "))
num2=float(input("Enter the number : "))
print("1. for Addition")
print("2. for subtration")
print("3. for Multiplication")
print("4. for Divison")
print("5. for modulus")
char = input("Enter the choice(1,2,3,4,5): ")
if char == "1":
    print("Addition of two number is : ",num1+num2)
elif char == "2":
    print("Subtration of two number is : ",num1-num2)
elif char == "3":
    print("Multiplication of two number is : ",num*num2)
elif char == "4":
    print("Divison of two number is : ",num1/num2)
elif char == "5":
    print("Modulus of two number is : ",num1%num2)
else :
    print("Invalid choice")
    print("input valid choice")




