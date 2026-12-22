# #Exception
# #Example1:
# print("This is starting point of the program")
# print("This is starting point of the program")
# print("This is starting point of the program")
# #abovelines will execute fine till the exception occurs
# print(x)#when this line executes then program terminates and it will not execute next line of code

# print("This is end point of the program")

#Example2: Excepition and handling the exceptiom
# print("This is starting point of the program")
# print("This is starting point of the program")
# print("This is starting point of the program")
# #abovelines will execute fine till the exception occurs
# try:
#     print(x)#when this line executes then program terminates and it will not execute next line of code
# except:
#     print("Exception occured...") 

# print("This is end point of the program")


#Example3:
# print("This is starting point of the program")
# print("This is starting point of the program")
# print("This is starting point of the program")
# #abovelines will execute fine till the exception occurs
# try:
#     #print(10/2)#5.0 works fine
#     print(10/0)#when this line executes then program terminates and it will not execute next line of code
# except ZeroDivisionError:
#     print("Exception occured and handled here...") 

# print("This is end point of the program")

#Example3:
#Multiple except blocks
#use of try, except, else and finally block
# print("this is the starting point")
# print("this is the starting point")

# try:
#     n1,n2=10,0
#     res=n1/n2
#     print("Result is: ",res)
# except ZeroDivisionError:
#     print("Thrown ZeroDivisionError exception...")
# except SyntaxError:
#     print("Thrown SyntaxError exception")
# except:
#     print("Exception handled...")
# else:#this else blocks execute if no exception occuered
#     print("No exception occured")
# finally:#this blocks executes always weather the exception occured or not
#     print("finally blocks executes always weather the exception is occured or not...")

# # print("this is the end point")

#Example4: raising our own exception
#User defined exception
def evenOrOdd(num):
    if num<=0:
        raise ValueError("Only integers are allowed, 0 is not a even or odd number...")
        #user defined exception
    if num%2==0:
        print("Even number...")
    else:
        print("Odd number...")

#call that function:

# evenOrOdd(8)#Even number...
# evenOrOdd(5)#Odd number...
# evenOrOdd(-1)# Only integers are allowed, 0 is not a even or odd number...

#Say some other user is using thi sfuntion the ha has to handle this exception based in the input he pass.
print("Checking the numer is even or not by calling the funtion")
print("Some other user is calling my function which has user define exception in it...")
num=-1
try:
    evenOrOdd(num)
except ValueError:
    print("ValueError excepton occured and handled...")

print("Program is completed...")



