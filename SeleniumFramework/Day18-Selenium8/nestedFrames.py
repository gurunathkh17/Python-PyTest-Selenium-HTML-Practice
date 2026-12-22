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
driver.get("https://the-internet.herokuapp.com/frames")
driver.maximize_window()
time.sleep(2)
driver.find_element(By.LINK_TEXT,"Nested Frames").click()
time.sleep(3)

#Switch to parent frame
parentFrame = driver.find_element(By.NAME,"frame-top")
driver.switch_to.frame(parentFrame)
time.sleep(2)

#switch to childframe1 element

childFrame1 = driver.find_element(By.NAME,"frame-left")
driver.switch_to.frame(childFrame1)
print(driver.find_element(By.TAG_NAME,"body").text)

# #switch to childframe2 element
driver.switch_to.parent_frame()
childFrame2 = driver.find_element(By.NAME,"frame-middle")
driver.switch_to.frame(childFrame2)
print(driver.find_element(By.TAG_NAME,"body").text)
#
# #switch to childframe3 element
driver.switch_to.parent_frame()
childFrame3 = driver.find_element(By.NAME,"frame-right")
driver.switch_to.frame(childFrame3)
print(driver.find_element(By.TAG_NAME,"body").text)




