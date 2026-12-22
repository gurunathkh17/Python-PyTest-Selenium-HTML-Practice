import openpyxl

#Steps to get data from excel sheet
#Get Excel File path->Workbook->Sheets->Rows->Cells
file="C:/Users/HOME/Desktop/Python Practice/PythonLearning-24-11-2026/PythonLearning-24-11-2026/Write_Data_to Excel-driven_Testing.xlsx"

workbook=openpyxl.load_workbook(file)

#sheet=workbook["Sheet1"]#To which sheet we need to write mention that sheet name
#here we are writing data to Sheet1
#workbook["Sheet1"] - we use sheet name when we havea multiplt shee in the excel
# if we have only one sheet then use below code
sheet=workbook.active

#write the no. of rows and columns to be write in the excel sheet
for r in range(1,6):#Writing 5 rows to the excel sheet
    for c in range(1,4):#Writing 3 columns to the excel sheet
        sheet.cell(r,c).value="Welcome" #this line all the 6 rows and columns will be written with "Welcome"
workbook.save(file) # after writing the data into the excel sheet we need to save it so this line saves it.


print("Data successfully written into the Excel sheet...")