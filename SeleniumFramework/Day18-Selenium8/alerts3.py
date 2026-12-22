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
#direct url
#driver.get("https://the-internet.herokuapp.com/basic_auth")

#Authenitcated pop up/alert -> injecting username and password in the url
driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")

driver.maximize_window()
time.sleep(2)
