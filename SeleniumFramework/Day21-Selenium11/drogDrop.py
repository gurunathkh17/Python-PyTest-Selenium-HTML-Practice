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
ops.add_argument("--disable_notifications--")

driver=webdriver.Chrome(options=ops)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)

source_ele = driver.find_element(By.XPATH,"//p[text()='Drag me to my target']")
time.sleep(2)
target_ele = driver.find_element(By.XPATH,"//p[text()='Drop here']")
time.sleep(2)

#Mouse operations
#dragAndDrop
action = ActionChains(driver)
action.drag_and_drop(source_ele,target_ele).perform()
time.sleep(2)
print(input("Press enter to close the browser"))



