from selenium import webdriver
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
import time

#LOcators: ID, NAME
# driver=webdriver.Chrome()
# driver.get("https://www.saucedemo.com/inventory.html")

# driver.maximize_window()
# driver.find_element(By.ID,"user-name").send_keys("standard_user")
# driver.find_element(By.ID,"password").send_keys("secret_sauce")
# driver.find_element(By.NAME,"login-button").click()
# time.sleep(3)

# driver.find_element(By.ID,"add-to-cart-sauce-labs-backpack").click()
# time.sleep(3)

#Locators: LINK_TEXT, PARTIAL_LINK_TEXT
driver=webdriver.Chrome()
driver.get("https://www.automationexercise.com/")
driver.maximize_window()
time.sleep(3)
#LINK_TEXT
# driver.find_element(By.LINK_TEXT,"Signup / Login").click()
# time.sleep(3)

# driver.find_element(By.CLASS_NAME,"continue-prompt-text").click()
# time.sleep(3)
# driver.find_element(By.ID,"dismiss-button-element").click()
# time.sleep(3)

#PARTIAL_LINK_TEXT
# driver.find_element(By.PARTIAL_LINK_TEXT,"Signup").click()
# time.sleep(3)

# #CLASS_NAME: Used to get multiple lements and we have to use find_elemsts() method here
# womens=driver.find_elements(By.CLASS_NAME,"productinfo")
# print(len(womens))# Total number of products present under products on the givne url page 

# #TAG_NAME:
# links=driver.find_elements(By.TAG_NAME,"a")
# print(len(links)) # Total number of links on this url

