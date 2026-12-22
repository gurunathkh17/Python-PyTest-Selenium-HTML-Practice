#calling the functions from another module
#we have to import the other module
# import caluclatorModule #this imports the entire module from the other class
# # add(2,3)#throws an error sayin add is not declared
# # mul(2,3)#same erro here

# #so we have to call other class methods using other modulename.methods()
# caluclatorModule.add(2,3)
# caluclatorModule.mul(2,3)

#Approach2:We can just import the required functions only from the other class also using below syntax
# from caluclatorModule import add,mul
# add(3,4)
# mul(3,4)

# #Approach3:
# from caluclatorModule import * # '*' -> menas all the functions from other module will be available to access
# add(3,4)
# mul(3,4)

