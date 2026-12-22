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
driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.maximize_window()
driver.implicitly_wait(10)

#open alert window by clicking on it
driver.find_element(By.XPATH,"//button[normalize-space()='Click for JS Prompt']").click()
time.sleep(2)
#switch to alert window using below command
alert = driver.switch_to.alert

print(alert.text)
alert.send_keys("Guru")
time.sleep(2)
#accept the alert
# alert.accept()
# time.sleep(2)

#cancel the alert
alert.dismiss()
time.sleep(2)