from xml.dom.xmlbuilder import Options

from selenium import webdriver
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
import time

ops = webdriver.ChromeOptions()
ops.add_argument("__disable_notifications")

driver=webdriver.Chrome(options=ops)
driver.get("https://www.gps-coordinates.net/my-location#google_vignette")
driver.maximize_window()
driver.implicitly_wait(10)
time.sleep(20)


