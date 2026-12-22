# #File Handling in Python
# #Writing data in the text:
# file=open("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/File Handling.txt",'w')
# file.write("This is my 1st statement...\n")
# file.write("This is my 1st statement...\n")
# file.write("This is my 1st statement...\n")
# file.close()
# print("Program is completed...")


# #Reading the data from the file
# file=open("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/File Handling.txt",'r')
# #print(file.read())#reads only all the lines from the file
# print(file.readline())#reads only 1st line from the file

#Example3: Add the data to the existing data in the file
#appendng the dat in to the text file
file=open("C:/Users/gurunatha.k/Desktop/PythonLearning-24-11-2026/File Handling.txt",'a')
file.write("This is 1st appended/added statement...\n")
file.write("This is 2nd appended/added...\n")
file.write("This is 3rd appended/added...\n")
file.close()
print("statemtns are appended/added ot the test file...")

