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

wikipedia_search_input=driver.find_element(By.XPATH,"//input[@id='Wikipedia1_wikipedia-search-input']")
print("Display status: ", wikipedia_search_input.is_displayed())
print("Enabled status: ", wikipedia_search_input.is_enabled())

#is_slected()
print("Default status...")
radioMale=driver.find_element(By.XPATH,"//input[@id='male']")
print(radioMale.is_selected())
radioFemale=driver.find_element(By.XPATH,"//input[@id='female']")
print(radioFemale.is_selected())

#selecct the radio button
print("After selecting the Male radio button...")
radioMale.click() #Select the Male radio button
time.sleep(2)
print(radioMale.is_selected())#True
time.sleep(2)
print(radioFemale.is_selected())#False

print("After selecting the Female radio button...")
radioFemale.click() #Select the Female radio butto
time.sleep(2)
print(radioFemale.is_selected())#True
time.sleep(2)
print(radioMale.is_selected())#False


