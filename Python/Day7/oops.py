#OOPS:

#Exampl1:
# class Class1:
#     def method1(self):
#         pass
#     def display(self):
#         print("Don...")
#     def display2(self,name):
#             print(name)

# #How to Create an object of the calss
# obj1=Class1()
# obj1.method1()
# obj1.display()
# obj1.display2("Guru")


# #Example2:
# class MyClass:
#     def m1(self):#This is instance methos
#         print("This is a instance method")
#     @staticmethod # we have to use @staticmethos annotation to create a static method
#     def m2(self,num):#this is a static method
#         print(num)

# #Create a object of MyClass to access calss instance variables/Mehotds
# obj=MyClass()
# obj.m1()
# #obj.m2(10,20)#static method can be called using object but not recommanded
# #SO we have to call static method directly using class name
# MyClass.m2(10,20)#10,20

#Exampl3:
# class MyClass:
#     #create a Class variables
#     a,b=10,20 #Class variables
#     def add(self):
#         #print(a,b)#Class variables a,b canot be accessed inside the method
#         #so we have to use self keyword to access calss variable inside the method
#         print(self.a + self.b)#Can be accessed/10,20
#     def mul(self):
#         print(self.a * self.b)
# #creat a object of MyCLass
# obj=MyClass()
# obj.add()
# obj.mul()


# #Example4:
# #gloabl variables, local variables and instance variables
# i,j=15,25 #global variables

# class MyClass:
#     a,b=10,20 #a,b are instance variables
#     def add(self,x,y):
#         print(x+y)#x,y are local variables
#         print(self.a+self.b)# a,b are class variables
#         print(i+j)#i,j are gloabl variables
# #Creat a object of MyClass to access those values
# obj=MyClass()
# obj.add(10,10)

# #Example5:
# #gloabl variables, local variables and instance variables
# a,b=15,25 #global variables

# class MyClass:
#     a,b=10,20 #a,b are instance variables
#     def add(self,a,b):
#         print(a+b)#local variables
#         print(self.a+self.b)#class variable
#         print(globals()['a']+globals()['b'])
        
# #Creat a object of MyClass to access those values
# # #create a object
# obj=MyClass()
# obj.add(5,7)

#Example6: Creating a multiple objects for a single class

# class MyClass:
#     def display(self, name):
#         print("Hello...",name)

# #create a object
# obj1=MyClass()
# obj1.display("Guru")

# #create a object2
# obj2=MyClass()
# obj2.display("Don")


#Example7:
#Constructor
# class MyClass:
#     #create a constructor
#     def __init__(self):
#         print("This is a constructor...")
#     def m1(self):
#         print("this is a method...")
#     def m2(self,x,y):
#         return (x+y)
    
# #Create a object of the class to access its properties
# obj1=MyClass()#here Constructor is called autometically so print statment so print statemtns inside the constructor will be printed here without the object as no need of onject to call the constructor
# obj1.m1()#here we need to call the method using object as method needs object to call/invoke the method
# #we have to all the method explicity usin ghte object
# res=obj1.m2(2,3)
# print(res)

#Example8:
# class MyClass:
#     name="Guru"
#     def __init__(self,name):#parameteriezes construcotr
#         print(name)
#         print(self.name)#To access class variables
# #create a object of the calss
# obj=MyClass("Don")#Consturctor is called
# #and this construcotrs expecting one arguments so we are passing "Don"

# #Exampl9:
# #Requirment:
#     #create one construcotr which accpets eid,ename,sal
#     #display() whihc prints eid,ename and sal
# class Emp:
#     def __init__(self,eid,ename,sal):
#         #eid,ename & sal are local variables but here we are initiziliz local variables as class variables using self keyword
#         self.eid=eid
#         self.ename=ename
#         self.sal=sal
#     def display(self):
#         print(f"{self.eid},{self.ename},{self.sal}")
# #create the object of this call to access those values
# obj1=Emp(23,"Guru",5000)#construcotr expects 3 parameters here
# obj1.display()

# #obj2
# obj2=Emp(25,"Don",7000)#construcotr expects 3 parameters here
# obj2.display()

#Exampl9:
#Requirment:
    #create one construcotr which accpets eid,ename,sal
    #other conctructor: to Print the eid,ename & sal
class Emp:
    def __init__(self,eid,ename,sal):
        #eid,ename & sal are local variables but here we are initiziliz local variables as class variables using self keyword
        self.eid=eid
        self.ename=ename
        self.sal=sal
    def __str__(self):
        return (self.ename)#returns only strin type of value
    
#create the object of this call to access those values
obj1=Emp(23,"Guru",5000)#construcotr expects 3 parameters here
print(obj1)#to see the returning value we have ot print the obj1


