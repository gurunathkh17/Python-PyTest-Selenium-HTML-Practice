import openpyxl

#Steps to get data from excel sheet
#Get Excel File path->Workbook->Sheets->Rows->Cells
file="C:/Users/HOME/Desktop/Python Practice/PythonLearning-24-11-2026/PythonLearning-24-11-2026/Data_driven_Testing.xlsx"

workbook = openpyxl.load_workbook(file)
sheet=workbook['Sheet1']

#get the no of rows which has a data
rows=sheet.max_row
print(rows)
columns=sheet.max_column
print(columns)

#Read all the rows and columns data from the excel sheet
for r in range(1,rows+1):
    for c in range(1,columns+1):
        print(sheet.cell(r,c).value,end="    ")
    print()
