#Conditional statements:
#if, if.. else, elif

#Example: Person is eligible for Vote or not
# # age=15
# age=19

# if age>=18:
#     print("Eligile for Voting")
# else:
#     print('Not elegible for Voting')

#Example2: 
# if True:
#     print("True condition...")
# else:
#     print("False condition...")

# #Example3:
# if 1:
#     print("One")
# else:
#     print("Zero")

#Example4:
#find a number is even or Odd number
# n=10
# n=11
# if (n%2==0):
#     print("even number")
# else:
#     print("Odd number")

#Example5:
#Using Ternary Operator
# n=10
# print("Even number") if (n%2==0) else print("Odd number")

#Example6: ef else - MUltiple statments in single line
# a=15
# {print('hello'),print('Python')} if a>10 else {print("hi"),print("Java")}


#Example 7 - Multiple conditions elif

# weekNo=9

# if weekNo==1:
#     print("Sunday") 
# elif weekNo==2:
#     print("Monday")
# elif weekNo==3:
#     print("Tuesday")
# elif weekNo==4:
#     print("Wednesaday")
# elif weekNo==5:
#     print("Thursday")
# elif weekNo==6:
#     print("Friday")
# elif weekNo==7:
#     print("Saturday")
# else:
#     print("Invalid weekNo")
    
#Assignmnets:
#1 Find the given number is positive or negative
# n=10
# n=-1
# if n>0:
#     print("Given munber is positive")
# else:
#     print("Given number is Negative")

#Assignemnt2
# #Find the largest of 2 numbers
# # a=10
# a=20
# b=15
# if a>=b:
#     print('a is greate than b ',a)
# else:
#     print('b is greater than a ',b)

#Assignment3
#find the largest of 3 numbers:
# a=40
# b=40
# c=40
# if (a == b == c):
#     print("All the numbers are equal")
# elif (a>=b and a>=c):
#     print('a is the largest number:',a)
# elif (b>=a and b>=c):
#     print("b is the largest number:",b)
# else:
#     print('C is the largest number:',c)

#Assignment4:
#Find the week number by providing the weekname as input
weekName="Guru"

if weekName=="Sunday":
    print("It's a Day1")
elif weekName=="Monday":
    print("It's a Day2")
elif weekName=="Tuesday":
    print("It's a Day3")
elif weekName=="Wednesday":
    print("It's a Day4")
elif weekName=="Thursday":
    print("It's a Day5")
elif weekName=="Friday":
    print("It's a Day6")
elif weekName=="Saturday":
    print("It's a Day7")
else:
    print("Invalid week name")