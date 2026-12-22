#Types of arguments in python

# def fun(i,j):#this is called as Positional arguments-Based on the postion the value will be passed
#     print(i,j)
# #fun call
# #fun(10,20):#this is called as Positional arguments-Based on the postion the value will be passed
# fun(j=20,i=30)#here we are specifying the value to the arguments so these are called Keyword arguemnts


#Example2: 
# def fun(i,j=50):
#     print(i,j)
# #fun call
# fun(10,20)##postional parameters, 20 will be assinged to J and default value 50 will be replaced by 20(run time value)
# fun(10)#here 2nd value is already assinged at the function decalration so no need to pass 2 values here for J

#Exampl3: keyword arguments
# def greetings(name,greetMessage):
#     print(greetMessage+ "  "+name)
# #func call
# greetings(name="Guru", greetMessage="Hello")#Hello  Guru
# greetings(greetMessage="Hello",name="Guru")#Hello  Guru

#Example4:
# def fun(a,b,c):
#     print(a,b,c)
# #fun call
# fun(10,20,30)#positional parameters
# fun(a=10, b=20, c=30)#keyword parameters
# fun(b=20,a=10,c=30)#keyword parameters
# fun(10,20,c=30)#combination of positional and keyword paramters
# fun(10,b=20,c=30)#combination of positional and keyword paramters
# #fun(10,b=20,30)#Syntax error becoz Positional arguments must be present before any keyword arguements
# #in above line - SyntaxError: positional argument follows keyword argument
# fun(10,30,b=20)#Throws runtime erro becoz b is already assigned with a value at 2nd place but we are tryingto assign value again to b at 3rd place so it throiws an erro
# #above line - syntanctically correct but logically wrong so it thoriws an erro at run time

#Example5: function can also returns multiple values
def largest(a,b):
    if a>b:
        return a,b 
    else:
        return b,a 

#func call
# print(largest(10,20)) 
# print(largest(200,20)) 
res1=largest(10,20)
#here res1 return type is tuple
print(res1)
