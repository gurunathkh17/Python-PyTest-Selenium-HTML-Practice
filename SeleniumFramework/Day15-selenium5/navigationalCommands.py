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
driver.get("https://www.snapdeal.com/")
driver.maximize_window()
time.sleep(3)
driver.get("https://www.amazon.com/")
time.sleep(3)

#to go back to previous(1st url) then use below command
driver.back()#takes to previous page
driver.forward()#takes to next page
time.sleep(3)
driver.refresh()

time.sleep(3)