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

ops = webdriver.ChromeOptions()
ops.add_argument("--disable_notifications")

driver=webdriver.Chrome(options=ops)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)

#Approach1: Scroll based on the pixels
# driver.execute_script("window.scrollTo(0,600)")
# time.sleep(2)

# #Approach2: Scroll till the element is visible
# #1st find the element o which we need to scroll to
# ele=driver.find_element(By.XPATH,"//button[@class='submit-btn']")
# driver.execute_script("arguments[0].scrollIntoView();",ele)
# time.sleep(2)
# print(input("Press enter to close the browser"))

#Approach3: Scroll to the end of the page

driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
time.sleep(2)
#print(input("Press enter to close the browser"))

#To go to the top of the from the botton
driver.execute_script("window.scrollTo(0,-document.body.scrollHeight)")
time.sleep(2)
print(input("Press enter to close the browser"))

