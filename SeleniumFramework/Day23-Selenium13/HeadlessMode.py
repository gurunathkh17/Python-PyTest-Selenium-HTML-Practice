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


# driver=webdriver.Chrome(options=ops)
# driver.get("https://the-internet.herokuapp.com/download")
# driver.maximize_window()
# time.sleep(2)
import os
location=os.getcwd()#gives the current working directory/folder
#Chrome Browser
def headless_chrome():
    ops = webdriver.ChromeOptions()
    ops.add_argument('--headless')
    driver=webdriver.Chrome(options=ops)
    return driver

my_driver = headless_chrome()
my_driver.get("https://the-internet.herokuapp.com/download")
my_driver.maximize_window()
print(my_driver.title)
print(my_driver.current_url)

##Edge
# def headless_edge():
#     ops = webdriver.EdgeOptions()
#     ops.add_argument("--headless=new")
#     driver=webdriver.Edge(options=ops)
#     return driver
#
# my_driver = headless_edge()
# my_driver.get("https://the-internet.herokuapp.com/download")
# my_driver.maximize_window()
# print(my_driver.title)
# print(my_driver.current_url)

#FireFox Driver:
def headless_firefox():
    ops = webdriver.FirefoxOptions()
    driver=webdriver.Firefox(options=ops)
    ops.add_argument('--headless')
    return driver

my_driver = headless_firefox()
my_driver.get("https://the-internet.herokuapp.com/download")
my_driver.maximize_window()
print(my_driver.title)
print(my_driver.current_url)
