from xml.dom.xmlbuilder import Options

from selenium import webdriver
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
import time

ops = webdriver.ChromeOptions()
ops.add_argument("__disable_notifications")

driver=webdriver.Chrome(options=ops)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)

#Count no. of rows and columns (headers)
noOfRows=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr"))
noOfColumns=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr/th"))
print(noOfRows)#7
print(noOfColumns)#4


#Get specific Row and column data
# data=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr[5]/td[1]").text
# print(data)

#Get all the rows and columns data
# print("Printing all the rows and colums data....")
#
# for row in range(2,noOfRows+1):
#     for column in range(1,noOfColumns+1):
#         data=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(row)+"]/td["+str(column)+"]").text
#         print(data,end='            ')
#     print()
# time.sleep(2)

#Scenario 4: get the data based on the condition(list the book nme whose name is Mukesh)
for row in range(2,noOfRows+1):
    authorName=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(row)+"]/td[2]").text
    if authorName == "Mukesh":
        bookName = driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(row)+"]/td[1]").text
        price = driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(row)+"]/td[4]").text
        print(bookName,"          ",authorName,"   ",price)

