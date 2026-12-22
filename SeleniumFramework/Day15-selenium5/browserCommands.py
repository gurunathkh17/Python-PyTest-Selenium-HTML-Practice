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
driver.maximize_window()
time.sleep(3)

driver.find_element(By.LINK_TEXT,"OrangeHRM, Inc").click()
time.sleep(5)
# driver.close()#closes the single browser window where the driver is focused, Here driver points tooriginal window so original winw will be closed not the newly opened window
# time.sleep(3)
# print(input("Pres Entr to close the browser..."))

driver.quit() # Closes all the opened browser at a time.
#quit command basicaly kill the browser drivers, at user side it just closes the windows
