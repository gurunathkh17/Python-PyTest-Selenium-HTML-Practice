#Inherutance

#Example1:
#Single inheritance

# class A:
#     def m1(self):
#         print("this is m1() from calss A")
# class B(A):#B(A) menas B is the child of A and A is the parent of B
#     def m2(self):
#         print("this is m2() from class B")

# #create a object of B
# bobj=B()
# bobj.m2()
# bobj.m1()


#Example2: of single inheritance
# class A:
#     x,y=10,20
#     def m1(self):
#         print(self.x + self.y)

# class B(A):
#     a,b=100,200
#     def m2(self):
#         print(self.a - self.b)

# #now class B contains 4 variables parent class variables+B claas variables
# bobj=B()
# bobj.m1()
# bobj.m2()

#If we create th object of class A then we cannot acces the class B variables and methods

#Example3: Multilevel inheritance
# class A:
#     x,y=10,20
#     def m1(self):
#         print(self.x + self.y)

# class B(A):
#     a,b=100,200
#     def m2(self):
#         print(self.a - self.b)

# class C(B):
#      i,j=2,3
#      def m3(self):
#          print(self.i * self.j)
    
# #now class C contains 4 variables parent class variables+B claas variables
# cobj=C()
# cobj.m1()
# cobj.m2()
# cobj.m3()

# #If we create the object of B then we can access only class A & B properties
# #If we create the object of A then we can access only class A properties
# #If we create the object of C then we can access only class A, B & C properties

# #Example3: Heirarchy inheritance
# #one parent and multiple chailds
# class A:
#     x,y=10,20
#     def m1(self):
#         print(self.x + self.y)

# class B(A):
#     a,b=100,200
#     def m2(self):
#         print(self.a - self.b)

# class C(A):
#      i,j=2,3
#      def m3(self):
#          print(self.i * self.j)

# #create the object of B()
# bobj=B()
# bobj.m1()#30
# bobj.m2()#-100

# #create the object of C()
# cobj=C()
# cobj.m1()#30
# #cobj.m2()#Cannot acces m2 as m2 belongs to Class B and there is not relation between Class B and Class C
# cobj.m3()#6


#Example5: Multiple inheritance
# #Multiple parent and One chailds
# class A:
#     x,y=10,20
#     def m1(self):
#         print(self.x + self.y)

# class B:
#     a,b=100,200
#     def m2(self):
#         print(self.a - self.b)

# class C(A,B):
#      i,j=2,3
#      def m3(self):
#          print(self.i * self.j)

# #create the object of C()
# cobj=C()
# cobj.m1()#30
# cobj.m2()#-100
# cobj.m3()#6

#Example6: Method overriding-Same method name but different impelimentation
# class A:
#     def m1(self):
#         print('this is m1() from calss A')
# class B(A):
#     def m1(self): #same method name but different implementation
#         print('this is the m1() from class B')
#         super.m1()#this calls the method from super/parent class,so that we can access super class method thorugh child class
# #create te object fo B
# bobj=B()
# bobj.m1()#m1() from B class will be executed here

# #if we want ot invoke the parent class method m1() 
# # then we have to use the super keywork 
# #we have to declare the super.m1() in the child class
# #so that we can access super class method thorugh child class

#Example7:
# class A:
#     a,b=10,20
   
# class B(A):
#     i,j=100,200
#     def m(self,x,y):
#         print(x+y)
#         print(self.i+self.j)
#         print(self.a+self.b)

# bobj=B()
# bobj.m(2,3)

#Example8: How ot override the variables
# class Parent:
#     name="Scott"

# class Child(Parent):
#     name="Don"#Overridingt the variables
#     def test(self):
#         print(super().name)

# cobj=Child()
# print(cobj.name)#Don
# cobj.test()#Scott

##xample 9: Overriding the mathod
# class Bank:
#     def rateOfInterest(self):
#         return 0
# class XBank(Bank):
#     def rateOfInterest(Self):
#         return 10
# class YBank(Bank):
#     def rateOfInterest(Self):
#             return 12

# #Create an object of XBank
# objx=XBank()#10
# print(objx.rateOfInterest())

# #YBank
# objy=YBank()#12
# print(objy.rateOfInterest())

#Example 10:Polymorphism Overloading
#Same method name but different parameters
# class Human:
#     def sayHello(self,name=None):
#         if name is not None:
#             print("Hello "+name)
#         else:
#             print('Hi')

# h=Human()
# h.sayHello("Guru")#with parameter #Hello Guru
# h.sayHello()#without parameter # Hi
# #here same methond name but different parameter 
# #and same method behaves different in different situation so its called polymorphism


#Example2: for Overloading
class Calculation:
    def add(self,a=0,b=0,c=0):
        print(a+b+c)

#create the object of Calculation class
cal=Calculation()
cal.add()#0
cal.add(1,2)#3
cal.add(1,2,3)#6










