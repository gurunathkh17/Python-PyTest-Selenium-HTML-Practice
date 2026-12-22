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
driver.get("https://www.google.com/")
driver.maximize_window()
time.sleep(3)
#implecit wait():
#this implicit wait is applicable to all the elements present in this page
driver.implicitly_wait(10)

searchBox=driver.find_element(By.NAME,"q")
searchBox.send_keys("Selenium")
searchBox.submit()
# time.sleep(3)

driver.find_element(By.XPATH,"(//h3[text()='Selenium'])[1]").click()
# time.sleep(3)
