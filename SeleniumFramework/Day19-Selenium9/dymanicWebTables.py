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
ops.add_argument("--disable_notifications--")

driver=webdriver.Chrome(options=ops)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)

#Dynamica tables handling:
#total rows in a table
noOfRows = len(driver.find_elements(By.XPATH,"//tbody[@id='rows']/tr"))
time.sleep(2)
# print(len(noOfRows))
print("Total number of rows in a table:",noOfRows)

count=0
for r in range(1,noOfRows+1):
    cpu = driver.find_element(By.XPATH,"//tbody[@id='rows']/tr["+str(r)+"]/td[5]").text
    print(cpu)
    time.sleep(2)

print(input("Press enter to close the browser..."))
