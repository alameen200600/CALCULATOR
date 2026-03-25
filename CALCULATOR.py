print("AL-AMEEN CALCULATOR ")

a= eval(input("ENTER THE FIRST NUMBER>>> "))

print("1. Addition ")
print("2. Subtraction ")
print('3. Multiplication ')
print("4. Division ")

option= eval(input("Select the option below>>> "))

b= eval(input("ENTER THE SECOND NUMBER>>> "))

if option== 1:
    result= a+b
    print(result)
elif option== 2:
    result= a-b
    print(result)
elif option== 3:
    result= a*b
    print(result)
elif option== 4:
    result= a/b
    print(int(result))
else:
    print("Please Check the option")

