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
import os
location=os.getcwd()
ops=webdriver.ChromeOptions()
driver=webdriver.Chrome(options=ops)
driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.maximize_window()
time.sleep(2)

#Saves as a .png file
#driver.save_screenshot("C:/Users/HOME/Desktop/Python Practice/PythonLearning-24-11-2026/PythonLearning-24-11-2026/SeleniumFramework/Day23-Selenium13/screenshot.png")
#driver.save_screenshot("location/screenshot.png")

#saves as a file
driver.get_screenshot_as_file("location/screenshot.png")