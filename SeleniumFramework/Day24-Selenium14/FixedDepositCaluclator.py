from xml.dom.xmlbuilder import Options

from selenium import webdriver
from selenium import webdriver
from selenium.webdriver.common import keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
import time

driver = webdriver.Chrome()
driver.get("https://www.moneycontrol.com/personal-finance/tools/FD-calculator")
driver.maximize_window()
time.sleep(3)

file="C:/Users/HOME/Desktop/Python Practice/PythonLearning-24-11-2026/PythonLearning-24-11-2026/Data driven_Testing-Utility.xlsx"

from XlUtils import *

rows=getRowCount(file,sheetName="Sheet1")
print(rows)


def select_frequency(frequency):
    if frequency == "Monthly":
        driver.find_element(By.XPATH, "//span[text()='Monthly']").click()

    elif frequency == "Quarterly":
        driver.find_element(By.XPATH, "//span[text()='Quaterly']").click()

    elif frequency == "Half Yearly":
        driver.find_element(By.XPATH, "//span[text()='Half Yearly']").click()

    elif frequency == "Yearly":
        driver.find_element(By.XPATH, "//span[text()='Yearly']").click()

    else:
        raise ValueError("Invalid frequency: " + str(frequency))


for r in range(1,rows+1):
    amount = readData(file,"Sheet1",r,1)
    time.sleep(2)
    period = readData(file, "Sheet1", r, 2)
    time.sleep(2)
    rateOfReturn = readData(file, "Sheet1", r, 3)
    time.sleep(2)
    frequency = readData(file, "Sheet1", r, 4)
    time.sleep(2)
    select_frequency(frequency)

    TaxRate = readData(file, "Sheet1", r, 5)
    time.sleep(2)
    PostTaxAmount = readData(file, "Sheet1", r, 6)
    time.sleep(2)
    #passing the above data to the elements
    amount.clear()
    driver.find_element(By.XPATH,"//input[@class='valueinput']").send_keys(amount)
    time.sleep(2)
    period.clear()
    driver.find_element(By.XPATH, "//input[@id='edulonvalue_2']").send_keys(period)
    time.sleep(2)
    rateOfReturn.clear()
    driver.find_element(By.XPATH, "//input[@id='edulonvalue_3']").send_keys(rateOfReturn)
    time.sleep(2)
    TaxRate.clear()
    driver.find_element(By.XPATH, "//input[@id='edulonvalue_4']").send_keys(TaxRate)
    time.sleep(2)
    #click on Submit button
    driver.find_element(By.XPATH,"//a[text()='Submit']").click()
    time.sleep(2)
    #Now get the Post Tax Amount field value
    # driver.find_element(By.XPATH,"").text
    # To select Frequency from UI

print(input("Press enter to close the browser"))





