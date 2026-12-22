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
driver.get("https://demoqa.com/text-box?utm_source=chatgpt.com")
driver.maximize_window()
time.sleep(3)

file="C:/Users/HOME/Desktop/Python Practice/PythonLearning-24-11-2026/PythonLearning-24-11-2026/Data driven_Testing-Utility2.xlsx"

from XlUtils import *

rows=getRowCount(file,sheetName="Sheet1")
print(rows)

columns=getColumnCount(file,sheetName="Sheet1")
print(columns)

for r in range(2, rows+1): #starts from 2 becoz 1st row contains headers so its starts from row 2

    name = readData(file, "Sheet1", r, 1)
    email = readData(file, "Sheet1", r, 2)
    currentAddress = readData(file, "Sheet1", r, 3)
    permanentAddress = readData(file, "Sheet1", r, 4)

    print(name, email, currentAddress, permanentAddress)

    #Enter the above data into the webiste input fields
    driver.find_element(By.XPATH,"//input[@id='userName']").send_keys(name)
    time.sleep(1)
    driver.find_element(By.XPATH, "//input[@id='userEmail']").send_keys(email)
    driver.find_element(By.XPATH, "//textarea[@id='currentAddress']").send_keys(currentAddress)
    driver.find_element(By.XPATH, "//textarea[@id='permanentAddress']").send_keys(permanentAddress)
    time.sleep(3)
    #Click submit
    driver.execute_script("window.scrollTo(0, 300)")
    time.sleep(2)
    driver.find_element(By.XPATH, "//button[text()='Submit']").click()
    time.sleep(2)
    driver.refresh()
    time.sleep(3)
print(input("Press enter to eclose he browser..."))
