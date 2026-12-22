#accessing the classes and its values from other module to this module

#Approach1:
# import a
# import b

# #to access the object of the calss Animal from otehr module
# #we have to create the objects of it
# obj1=a.Animal()
# obj1.display()

# obj2=b.Bird()
# obj2.display()

#Approach2:
from a import Animal
from b import Bird
obj1=Animal()
obj1.display()

obj2=Bird()
obj2.display()

