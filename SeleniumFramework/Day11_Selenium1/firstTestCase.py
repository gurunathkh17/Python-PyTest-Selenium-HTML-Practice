#TC to Automate
#Steps:
#1.Open the chrome browser
#2.OPen orange hrm application
#3.enter username
#4.enter password
#5.Click on login
#6.Capture the title of the home page (Actual title)
#7.Verify title of the page: OrangeHRM (Expected)
#8.Close browser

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
time.sleep(3)
driver.find_element(By.NAME,"username").send_keys("Admin")
time.sleep(1)
driver.find_element(By.NAME,"password").send_keys("admin123")
time.sleep(1)
driver.find_element(By.XPATH,"//button[@type='submit']").click()
time.sleep(5)

actualTitle = driver.title
print(actualTitle)
expectedTitle = "OrangeHRM"


if actualTitle==expectedTitle:
    print("Login Test passed...")
else:
    print("Login Test failed...")

