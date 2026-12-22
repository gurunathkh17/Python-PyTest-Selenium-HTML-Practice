#List
# #example: how to create a list in python
# lst1 = [10,20,30,40]#list with same data type
# lst2 = [1,2,'Guru','ban',10.7]#list with different data type
# lst3=['apple',"banana","Gova"]

# #empty list:
# lst4=[]#empty list

# #How to print list:
# print(lst1)
# print(lst2)
# print(lst3)
# print(lst4)

#Example2:
##Accessing items from the list:
# lst1=['apple',"banana",'Gauva']
# #in list values starts from the o index
# #to access 1st item
# print(lst1[0])
# print(lst1[2])
# print(lst1[-1])
# print(lst1[-2])

# #Example3: Get multiple values from the list/range of indexes
# lst1=['apple','Banana','Gauva','CHerry',"Oragen"]
# print(lst1[2:5])#['Gauva', 'CHerry', 'Oragen']

# print(lst1[-4:-1])#['Banana', 'Gauva', 'CHerry']


#Example 4: How to change the items/values in the lists
# lst1=['apple','Banana','Gauva','CHerry',"Oragen"]
# print(lst1)
# lst1[0]="Guru"
# print(lst1)

#Example 5: Read list items/values using for loop
# lst1=['apple','Banana','Gauva','CHerry',"Oragen"]
# for i in lst1:
#     print(i)

#Example 6: CHeck if the item is present in the list or not
# lst1=['apple','Banana','Gauva','CHerry',"Oragen"]
# print('apple' in lst1)#Returns True if present

# if "Guru" in lst1:
#     print("Yes, Banana is present in the lst1...")
# else:
#     print("No, Banana is not present in the list...")

#Example 7: lengt()->Find the no. of items present in the list
# lst1=['apple','Banana','Gauva','CHerry',"Oragen"]
# print(len(lst1))# 5

#Example 8: Add new item to the list
#To add items to the list we have 2 options,
#1.Using append() function
#2.Using insert() function

#append(): Adds the new item to the end of the list always
# lst1=['apple','Banana','Gauva','CHerry']
# # lst1.append("Guru")
# # print(lst1)

# #insert(): inserts/adds the new item at the specific location in the list
# lst1.insert(1,"Guru")
# print(lst1) #['apple', 'Guru', 'Banana', 'Gauva', 'CHerry']


#Example 9:  Remove the items from the list:
lst1=['apple','Banana','Gauva','CHerry']
#3 methods are available

#1.pop(): using pop() we can remove the item from the list
# lst1.pop(0)
# print(lst1)

#2.del: Using a del keyword can also remove the item from the list
# del lst1[1] 
# print(lst1)

#3.clear(): Clearr/deltes all the elements from the list
# lst1.clear()
# print(lst1)

#Example10: copy from list1 to lst2
#Approach1:
# lst1=[10,20,40]
# lst2=list(lst1)
# print(lst2)

#Approach2: using copy() fun
# lst1=[20,40,50]
# lst2=lst1.copy()
# print(lst2)

#Approach3: 
lst1=[20,40,50]
lst2=lst1
print(lst2)


#Example11: combine/Join the lists:
#Approach1:
# lst1=['a',"b",'c']
# lst2=[1,2,3]
# print(lst1+lst2)#conctenation

# #Approach2: extend() fun
# lst1=['a',"b",'c']
# lst2=[1,2,3]
# lst1.extend(lst2)
# print(lst1)

#Example13: Compare lists
# lst1=[1,2,3]
# lst2=['a',"b",'c']

# if lst1==lst2:
#     print("Lists are equal")
# else:
#     print("Lists are not equal")
