import openpyxl

#Steps to get data from excel sheet
#Get Excel File path->Workbook->Sheets->Rows->Cells
file="C:/Users/HOME/Desktop/Python Practice/PythonLearning-24-11-2026/PythonLearning-24-11-2026/Write_Different Data_to Excel-driven_Testing.xlsx"

workbook=openpyxl.load_workbook(file)
sheet=workbook.active

sheet.cell(1,1).value="123"
sheet.cell(1,2).value="Guru"
sheet.cell(1,3).value="Engineer"

sheet.cell(2,1).value="456"
sheet.cell(2,2).value="Don"
sheet.cell(2,3).value="Police"

workbook.save(file)

print("Data successfully written into the Excel sheet...")