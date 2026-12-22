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
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()
time.sleep(2)

parentWindId = driver.current_window_handle
print(parentWindId)

#below line opens another window and returns different id
driver.find_element(By.LINK_TEXT,"OrangeHRM, Inc").click()

#Noe get multiple/all window ids using
#window_handles command
# windowsIds = driver.window_handles
# parentWindId=windowsIds[0]
# childWindId=windowsIds[1]
#
# #switch to chid window
# driver.switch_to.window(childWindId)
# print("title of the child window:",driver.title)
#
# #switch to parent window
# driver.switch_to.window(parentWindId)
# print("title of the parent window:",driver.title)

#approach2: handling multiple window ids
# windowsIds = driver.window_handles
# print(windowsIds)
# for windowId in windowsIds:
#     driver.switch_to.window(windowId)
#     print(driver.title)

#approach3: close the specific winow based on my choice
windowsIds = driver.window_handles
print(windowsIds)
for windowId in windowsIds:
    driver.switch_to.window(windowId)
    if driver.title=='OrangeHRM: All in One HR Software for Businesses | OrangeHRM':
        driver.close()
        print("Child window is closed")
        break
driver.switch_to.window(parentWindId)
print(input("Press enter to close the parent browser"))
