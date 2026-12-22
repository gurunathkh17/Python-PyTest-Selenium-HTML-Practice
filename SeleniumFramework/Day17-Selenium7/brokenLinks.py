import requests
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
driver.get("http://www.deadlinkcity.com/")
driver.maximize_window()
driver.implicitly_wait(10)

#click on the link
#driver.find_element(By.LINK_TEXT,"Online Trainings").click()

#find total number of the links on the page
links = driver.find_elements(By.TAG_NAME,"a")
print(len(links))
count=0

for link in links:
   url=link.get_attribute('href')
   try:
      response=requests.head(url)
   except:
      None

   if response.status_code>=400:
      print(url, "is broken link")
      count+=1
   else:
      print(url, "is not a broken/Valid link")

print(f"Total number of broken links: {count}")
