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
driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html?utm_source=chatgpt.com")
driver.maximize_window()
time.sleep(2)

right_click = driver.find_element(By.XPATH,"//span[text()='right click me']")

#Mouse operations
#right click
action = ActionChains(driver)
action.context_click(right_click).perform()
time.sleep(2)
print(input("Press enter to close the browser"))



