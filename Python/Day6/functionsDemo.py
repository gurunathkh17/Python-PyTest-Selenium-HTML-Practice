#functions: User defined functions
#Example1:
#Creating a function
#To declare a function in python we use "def" keyword
#fun() without arguments
# def fun():
#     print("Hello...")
# #Call the function which is already created
# fun()# fun() calling here, Print statements within this function will be printed

#Example2: func() with arguments,
# def fun(name):
#     print("Hello", name)
#     # print(f"My name is {name}")

# #fun calling
# fun("Guru")# calling the fun with one parameter

#Example3:
# def cal(a,b):
#     return (a+b)

# #calling the fun
# result=cal(10,20)#It retunrs 30 but it wont print so we need ot store the returning value in some variable to use make use of it or to print the returning value
# print(result)

# print(cal(5,6))#Just priting the returning value and not storing it any variable ot make use of it in future


#Example4:
# def fun():
#     return #not returning anything here still by default python returns "None" here

# #call the fun:
# # fun()
# print(fun())#not returning anything here still by default python returns "None" here


# def fun():
#     i=10 # not priting anything, not returning anything here so if we call this fun() the it returns "None"

# #call the funct
# print(fun()) # not priting anything, not returning anything here so if we call this fun() the it returns "None"


#Ecample5:
# def cal(a,b):
#     # print(a+b)#this line print the value when you call this fun
#     return (a+b)#this just returns this value but wont print the value when we cal this fucn, we have to print it by writing manually
# #function calling here
# print(cal(1,2)) # 3

#Example6: 
