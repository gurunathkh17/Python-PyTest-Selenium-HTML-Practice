from selenium import webdriver
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
import time

driver=webdriver.Chrome()
driver.get("https://demoqa.com/checkbox")
driver.maximize_window()
driver.implicitly_wait(10)

#Selecting the below lement selects all the elements present under this Home
#driver.find_element(By.XPATH,"//span[@class='rc-tree-checkbox']").click()

#select only one checkbox
# driver.find_element(By.XPATH,"//span[@class='rc-tree-switcher rc-tree-switcher_close']").click()
#
# driver.find_element(By.XPATH,"//span[@aria-label='Select Desktop']").click()

#To select all/multiple checkboxes
#Get all the checkboxes elements
#nd the using for loop select all

#click on + to opens the checkboxes
# driver.find_element(By.XPATH,"//span[@class='rc-tree-switcher rc-tree-switcher_close']").click()
# checkboxes = driver.find_elements(By.XPATH,"//span[@role='checkbox' and contains(@aria-label,'D')]")
# print(len(checkboxes)) #3
# # for i in checkboxes:
#     i.click()
#     time.sleep(2)
#
# time.sleep(3)

#Select multiple checkboxes by choice
# for checkbox in checkboxes:
#     checkboxName=checkbox.get_attribute("aria-label")
#     if checkboxName=="Select Desktop" or checkboxName=="Select Downloads":
#         checkbox.click()
# time.sleep(3)

#select the last 2 checkboxes
#total checkboxes - 2(last 2 checkboxes to select)
#3-2 = 1 so the starting point is 1
# for i in range(len(checkboxes)-2, len(checkboxes)):
#     checkboxes[i].click()
#
# time.sleep(3)


driver.find_element(By.XPATH,"//span[@class='rc-tree-switcher rc-tree-switcher_close']").click()
checkboxes = driver.find_elements(By.XPATH,"//span[@role='checkbox' and contains(@aria-label,'D')]")
print(len(checkboxes)) #3
for i in checkboxes:
    i.click()
    time.sleep(2)

time.sleep(3)
#Unselect multiple checkboxes
for i in checkboxes:
        i.click()
time.sleep(3)