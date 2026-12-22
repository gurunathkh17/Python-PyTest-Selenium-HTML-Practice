#Tuple
#Example1: creating a tuple
# t=()#empty tuple
# t=(1,2,3,)
# print(t)

#Example2: access tuple items
# t=(1,2,3,4)
# print(t[0])#1
# print(t[3])#4
# print(t[-1])#4
# print(t[-2])#3

#Example3: accesssing multiple values fro the tuple /range of indexes
# t=[2,3,4,5,6,7]
# print(t[2:5])#[4, 5, 6]
# print(t[-4:-1])


#Example4: Change the tuple values
#By default tuple does not allow to change th values as it is a immutable
#but we have a work aorund
#Convert the tuple to list and modify and then convert the list back to tuple

# tple=("apple",'cherry',"Gauva")
# print(tple)#['apple', 'cherry', 'Gauva']
# lst1=list(tple)
# print(lst1)
# #now change the values of list
# lst1[0]='Guru'
# print(lst1)
# #now convert the lst1 to tuple again
# tple=tuple(lst1)
# print(tple)#('Guru', 'cherry', 'Gauva')


# #Example4: Read all the items from the tuple using for loop
# tple=['1,2,3,4,5']
# for i in tple:
#     print(i)

#Example5:
#check an item is presen inside the tuple or not
# tple=('guru',"Gauva",'cherry')
# if 'guru' in tple:
#     print("Yes, Guru is present in the given tuple")
# else:
#     print("No, Guru is not present in the given tuple")

#Example6: no. of items in the tuple
# tple=('guru',"Gauva",'cherry')
# print(len(tple))#3

#Example7: Add items to the tuple - its not possible as its immutable
#but we can do it converting the tuple to list and modify in list and then convert back to tuple
# tple=('guru',"Gauva",'cherry')
# print(tple)
# #tple[0]="God"#throws an error durin grun time. # TypeError: 'tuple' object does not support item assignment
# #converting tuple to list
# lst1=list(tple)
# lst1.append(50)
# print(lst1)
# #convert lst1 to tuple
# tple=tuple(lst1)
# print(tple)


#Example10: copy tuple
# tple1=("guru","Gauva","cherry")
# tple2=tple1
# print(tple2)

#Example12: removing an item from tuple - is not possible as its immutable
# tple1=("guru","Gauva","cherry")
# #cannot delte items form tuple
# #del tple1[0]#TypeError: 'tuple' object doesn't support item deletion
# #full Tuple can be delted using del keyword
# del tple1
# print(tple1)#NameError: name 'tple1' is not defined

#Example12: Combine/joining the tuple
# tple1=(1,2,3)
# tple2=('a',"b",'c')
# print(tple1+tple2)#concatenation

#Example13: Compare tuples
tple1=(1,2,3)
tple2=('a',"b",'c')

if tple1==tple2:
    print("Tuples are equal")
else:
    print("Tuples are not equal")