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
time.sleep(2)

#contains & start-with() methods in Xpath
driver.find_element(By.XPATH,"//input[contains(@id,'name')]").send_keys("Guru")
driver.find_element(By.XPATH,"//input[contains(@id,'email')]").send_keys("abc@gmail.com")
time.sleep(3)

#text() functionin Xpath
driver.find_element(By.XPATH,"//a[text()='Udemy Courses']").click()
time.sleep(3)
