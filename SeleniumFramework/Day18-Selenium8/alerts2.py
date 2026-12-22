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
driver.get("https://mail.rediff.com/cgi-bin/login.cgi")
driver.maximize_window()
driver.implicitly_wait(10)

driver.find_element(By.XPATH,"//button[normalize-space()='Log In']").click()

time.sleep(2)
#driver.switch_to.alert.accept()
alert_txt=driver.switch_to.alert
print(alert_txt.text)
