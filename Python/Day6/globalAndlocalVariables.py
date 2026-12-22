# #Global and Local variables
# global_variable=20#Gloabl variable created out side the function
# #Gloabl variable can be accessd anywhere within the same program

# def fun():
#     local_variable=10 #local variable created in side the function
# #local variable can be accessd only within the same function
#     print(local_variable)#10
#     print(global_variable)#20, global variable can be accessed anywhere in the program so it prints 20 here

# #fun calling
# fun() # 10, 20

# #calling the local variable outside the function
# #print(local_variable)#Throws an error - NameError: name 'local_variable' is not defined
# print(global_variable)#20, global variable can be accessed anywhere in the program so it prints 20 here


#Example2:
# xy=100 #global variable

# def cool():
#     xy=200 # Local variable
#     print(xy)#prints the value from the local variable

# #func calling
# cool()#100 - #prints the value from the local variable
# #If the global variable and local variable name is same then the inside the fucntion if we print the same variable then the local variable value willbe ptrinted

#Example3: 
# xy=100 #global variable

# def cool():
#     #global xy=200 #invalid statments. cannot assign the value in the same line for gloable variable
#     global xy # this say we are reffering to gloabl variable sp here xy will becoma gloabla variable not a local variable
#     xy=200 # gloabl variable
#     print(xy)#prints the value from the gloabl variable after updating it
# #fun caling
# cool() # 200
# #accessing the xy(global variable) outside the function
# print(xy)#200


#Example4:
# x=100 #global variable
# def cool():
#     global x
#     x=20
#     print(x)

# #fun calling
# # cool()#20
# # print(x)#20, 10 will not print as gloabl variable value is changed inside the funcion

# #to print the original value of a global variable the we should not call the function then it prints original values of global variable
# print(x)#10

#Example5:
def cool():
    global x #valid, can be declared gloabl variable inside the function directly even thoug the global variable is not created inside the func.
    x=100
    print(x)

#fun call
cool()
print(x)#able to access becoa its a global variable, based on the gkeyword gloabl we can identify the gloable variable.
