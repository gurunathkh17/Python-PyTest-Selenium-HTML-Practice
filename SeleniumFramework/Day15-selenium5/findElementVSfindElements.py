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
time.sleep(1)

#find_element()
#returns single Web element
#Scenario1: Locator matching with single element
# element = driver.find_element(By.XPATH,"//input[@id='name']")
# element.send_keys("Guru")

# #Scenario2: single locator matchig with multiple elements
# element = driver.find_element(By.XPATH,"//div[@id='PageList1']//a")
# print(element.text) # even though the multiple elemens are available then
# #find_element() method returns the 1st matcching element

#Scenario3: NoSuchElement exception
# element = driver.find_element(By.XPATH,"//input[@id='name2']")
# element.send_keys("Guru")

#find_elements() -> retunrs multiple elements
#Scenario1: Locator matching with single element
# elements = driver.find_elements(By.XPATH,"//input[@id='name']")
# print(len(element))#1 (size of the element)
# elements[0].send_keys("Guru")

#Scenario2: single locator matchig with multiple elements
# elements = driver.find_elements(By.XPATH,"//div[@id='PageList1']//a")
# print(len(elements)) # 3, it has 3 elements ni it
# #to get the text of the 1st elements use below
# # print(elements[0].text)
#
# #To get text of all the elements the use for loop
# for i in elements:
#     print(i.text)

#Scenario3: NoSuchElement exception
elements = driver.find_elements(By.XPATH,"//input[@id='name2']")
print(len(elements))#returns empty list/ retunrs 0 size of the list