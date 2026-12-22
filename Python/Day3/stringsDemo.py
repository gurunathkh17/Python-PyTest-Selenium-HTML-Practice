# #Strings

# #Ways of creating a stings variable
# s='welcome'
# s1="Guru"

# s2=str("Gur")
# s2=str('Guru')

# #Creating empty string variables
# name=""
# name1=''
# name2=str()

#mutable and immutable:
#mutable: Can change the value of the variable

#immutable: Cannot change the value of the variable

#String is immutable:

# str1='Welcome'
# print(id(str1)) #id of str1 variable: 2264543723632

# str1=str1+"to Python" #creates a new variable in the memory and and the old variable value will be replaced with new str1 value
# print(id(str1))

#Example 3: use of + and *
# str="Guru"
# print(str+"Nath")

# str="Guru"
# print(str*2)# * prints given given multiple times, given 2 here it prints 2 times

#Example 4: Slicing:
str="welcome"
# print(str[1:3])#el
# print(str[:6])# if starting index is not given then it prints from 0 by default
# print(str[1:])

# print(str[1:-1])#elcom, -1 removes last 1 character and it wont print
# print(str[1:-2])#elco, -2 removes last 2 character and it wont print

#Example5: ord() and char()

#ord(): used to print ASCII number of a given character
# print(ord('A')) #65

# #char(): used to print ASCII character of a given number
# print(char(65)) #A

#Example 6: max(), min() and len()
# #max(): returns maximun character from the given string
# print(max("Guru"))#u
# #min():returns minimum character from the given string
# print(min("Guru"))#G
# #len():returns the length of the given string
# print(len("Guru"))#4

#Example 7: in, not inoperators:
# in -> Used to check the substring/string is a part of the given string and returns boolean value True/False
# s='welcome'
# print("come" in s)#True
# print("dance" in s)#False
# # not in -> Used to check the substring/string is a part of the given string and returns boolean value True/False, opposite of "in" operators
# print("come" not in s) #False
# print("dance" not in s)#True

#Example 8: String comparison
# str1='guru'
# str2="welcome"
# print(str1==str2)
# print(str1>str2)
# print(str1<str2)
# print(str1 != str2)
# print(str1>=str2)
# print(str1<=str2)


#Example 9:
# #searching for substrings
# s='welcome to python'
# print(s.count('o'))
# print(s.find('come'))#returns position value
# print(s.endswith('on'))
# print(s.startswith('pyth'))


#Example 10:
#Reverse a string:
# s='welcome'
# rev_str=''

# for i in s:
#     rev_str=i+rev_str #emoclew
# print(rev_str)##emoclew

#Approach2: using slicing operator
s='welcome'
print(s[::-1])#[0:till end:-1]#emoclew
#here -1 removes one character from last each time.

