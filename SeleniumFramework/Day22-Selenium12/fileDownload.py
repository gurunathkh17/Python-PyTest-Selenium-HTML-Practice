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
# def chrome_setup():
#     #To download the files into a deired folder then need to add below 3 lines of code
#     preferences = {"download.default_directory":location}
#     ops = webdriver.ChromeOptions()
#     ops.add_experimental_option("prefs",preferences)
#     #till here
#
#     driver=webdriver.Chrome(options=ops)
#     return driver
#
# my_driver = chrome_setup()
# my_driver.get("https://the-internet.herokuapp.com/download")
# my_driver.maximize_window()
# time.sleep(2)
# my_driver.find_element(By.XPATH,"//a[text()='Images.txt']").click()
# time.sleep(2)

#Edge Browser
# def edge_setup():
#     #To download the files into a deired folder then need to add below 3 lines of code
#     preferences = {"download.default_directory":location}
#     ops = webdriver.EdgeOptions()
#     ops.add_experimental_option("prefs",preferences)
#     #till here
#
#     driver=webdriver.Edge(options=ops)
#     return driver
#
# my_driver = edge_setup()
# my_driver.get("https://the-internet.herokuapp.com/download")
# my_driver.maximize_window()
# time.sleep(2)
# my_driver.find_element(By.XPATH,"//a[text()='Images.txt']").click()
# time.sleep(2)

#FireFox Driver:
def fireFox_setup():
    #To download the files into a deired folder then need to add below 3 lines of code

    ops = webdriver.FirefoxOptions()
#    ops.set_preference("browser.helperApps.neverAsk.saveToDisk", 2)

    #till here

    driver=webdriver.Firefox(options=ops)
    return driver

my_driver = fireFox_setup()
my_driver.get("https://the-internet.herokuapp.com/download")
my_driver.maximize_window()
time.sleep(2)
my_driver.find_element(By.XPATH,"//a[text()='Images.txt']").click()
time.sleep(2)