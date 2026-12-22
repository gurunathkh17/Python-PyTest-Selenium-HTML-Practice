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
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(3)

nameEle=driver.find_element(By.XPATH,"//input[@id='name']")
nameEle.send_keys("Guru")
time.sleep(2)

nameEle.clear()
time.sleep(1)

nameEle.send_keys("Don")

time.sleep(2)
print("Text value of the elements: ",nameEle.text)
print("get_attribute() of the elements: ",nameEle.get_attribute("value"))

