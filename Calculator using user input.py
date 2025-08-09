#    CALCULATOR:-   

#            //  % :- give us remainder
#           //  // :- give us Quatient
#          //   ** :- give us Square of the function



x = int(input("Enter the value of x: "))
y = int(input("Enter the value of y: "))
operation = input("Enter o/p{+,-,*,/,%,**,//}: ")
if operation == '+':
    print("x",operation,"y = ", x+y)
elif operation == '-':
    print("x",operation,"y = ", x-y)
elif operation == '*':
    print("x",operation,"y = ", x*y)
elif operation == '/':
    print("x",operation,"y = ", x/y)
elif operation == '%':
    print("x",operation,"y = ", x%y)
elif operation == '**':
    print("x",operation,"y = ", x**y)
elif operation == '//':
    print("x",operation,"y = ", x//y)
else:
    print("ERROR")
print("End")