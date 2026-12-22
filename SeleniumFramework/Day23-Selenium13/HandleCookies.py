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

from Python.Day2.formatingOutput import name

location=os.getcwd()
ops=webdriver.ChromeOptions()
driver=webdriver.Chrome(options=ops)
driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.maximize_window()
time.sleep(2)

#fetch how many cookies are created as soon as the browser is opened
#Capture cookies from the browser
cookies=driver.get_cookies()#
#every cookie will have a lots of attributes in it
print("Total no of cookies created: ",len(cookies))#

#Print details of all cookies
# for c in cookies:
#     print(c)

#get the specific attribute value from the each cookie
# for c in cookies:
#     print(c.get('name'),":",c.get('value'))

#Add new cookie to the browser
driver.add_cookie({"name":"MyCookie","value":"12345"})

cookies=driver.get_cookies()
print("Total no of cookies created after adding one cookie from the user: ",len(cookies))#

#Delete a specific cookie from the browser...
driver.delete_cookie("MyCookie")
cookies=driver.get_cookies()
print("Total no of cookies after deleting one cookie: ",len(cookies))#

#Delete all the cookies
driver.delete_all_cookies()
cookies=driver.get_cookies()
print("Total no of cookies after deleting all cookies: ",len(cookies))
