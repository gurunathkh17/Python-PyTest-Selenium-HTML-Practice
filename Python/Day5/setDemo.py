#set:
#xample: creating a set
# myset1={}#empty set
# print(myset1)

# myset2={'set1',"Apple","banana"}
# print(myset2)

#Example2: Access items from set
# myset2={'set1',"Apple","banana"}

# for i in myset2:
#     print(i)

#Example3: to check the valuse exist in set or not
# myset2={'set1',"Apple","banana"}
# if "Apple" in myset2:
#     print("Yes, Apple is present in myset2")
# else:
#     print("No, Apple is present in myset2")

#Example4: Adding items to the set
#Using add() and update() we cann add items to the set

#using add() - >Using add() we can add only single item to the list
# set1={'a',"b",'c'}
# set1.add('d')
# print(set1)

#Using update(): we can add multiple items to the list at a time
# set1={'a',"b",'c'}
# set1.update(['d',"e",'f'])
# print(set1)

#Example5: find the no. og items in a set
# set1={'a',"b",'c'}
# print(len(set1))

#Example6: Deleting/Remove an item from a set
#using a remove() and discard() we can remove/delte the items from set
#remove():
# set1={'a',"b",'c'}
# # set1.remove("c")
# set1.remove("d")#trying ot delete an items which is not present in the set, in that case it returns Key error
# print(set1)

#discard():
# set1={'a',"b",'c'}
# set1.discard("c")
# #set1.discard("d")#trying ot delete an items which is not present in the set, in that case it does not returns any error
# print(set1)

#Example7: Clear all items from set
# set1={'a',"b",'c'}
# set1.clear()
# print(set1)
# #To delte the entire set then use del keyword
# del set1
# print(set1)

#Example8: Join/combine teh 2 sets
#concatnation will not work here
#we have a union function to join the sets
# set1={'a',"b",'c'}
# set2={1,2,3}

# set3=set1.union(set2)
# print(set3)

#Approach2: Using update() func also we can join the sets
set1={'a',"b",'c'}
set2={1,2,3}

set1.update(set2)
print(set1)
