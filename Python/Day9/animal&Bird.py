#calling functions from the animal and Bird module in this module

#Approach1:
# import animal
# import bird
# #from animal
# animal.fly()
# animal.color()

# #from bird
# bird.fly()
# bird.color()

#Approach2:
# from animal import *
# from bird import *

#When the below fucntions are called then
#the methods from latest import will be printed
#To avoid that we have import the modules seperately
# fly()
# color()

from animal import *
fly()
color()
from bird import *
fly()
color()

