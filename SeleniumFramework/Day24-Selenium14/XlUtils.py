import openpyxl
from openpyxl.styles import PatternFill

# def getRowCount(file,sheetName):
#     workbook = openpyxl.load_workbook(file)
#     sheet=workbook[sheetName]
#     return sheet.max_row

def getRowCount(file, sheetName):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetName]

    count = 0

    for row in range(1, sheet.max_row + 1):
        if sheet.cell(row=row, column=1).value is not None:
            count += 1

    workbook.close()
    return count


# def getColumnCount(file,sheetName):
#     workbook = openpyxl.load_workbook(file)
#     sheet=workbook[sheetName]
#     return sheet.max_column


def getColumnCount(file, sheetName):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetName]

    count = 0

    for column in range(1, sheet.max_column + 1):
        if sheet.cell(row=1, column=column).value is not None:
            count += 1

    workbook.close()
    return count

def readData(file,sheetName,rownum,colnum):
    workbook = openpyxl.load_workbook(file)
    sheet=workbook[sheetName]
    return sheet.cell(row=rownum,column=colnum).value


def writeData(file,sheetName,rownum,colnum,data):
    workbook = openpyxl.load_workbook(file)
    sheet=workbook[sheetName]
    sheet.cell(rownum,colnum).value = data
    workbook.save(file)

# def fillGreenColor(file,sheetName,rownum,colnum):
#     workbook = openpyxl.load_workbook(file)
#     sheet=workbook[sheetName]
#     greenFill = PatternFill(start_color='60b212',end_color='60b212',fill_type='solid')
#     sheet.cell(rownum,colnum).fill=greenFill
#     workbook.save(file)


# def fillRedColor(file,sheetName,rownum,colnum):
#     workbook = openpyxl.load_workbook(file)
#     sheet=workbook[sheetName]
#     redFill = PatternFill(start_color='ff0000',end_color='ff0000',fill_type='solid')
#     sheet.cell(rownum,colnum).fill=redFill
#     workbook.save(file)
#
#
#
