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

ops = webdriver.ChromeOptions()
ops.add_argument("--disable_notifications--")

driver=webdriver.Chrome(options=ops)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)

minimum_slider = driver.find_element(By.XPATH,"//div[@id='HTML7']//span[1]")
time.sleep(2)
maximum_slider = driver.find_element(By.XPATH,"//span[@class='ui-slider-handle ui-corner-all ui-state-default']")
time.sleep(2)
print("Location of the slide before moving....")
print(minimum_slider.location)#{'x': 908, 'y': 2070}
print(maximum_slider.location)#{'x': 908, 'y': 2070}

#Mouse operations
# #slider
action = ActionChains(driver)
action.drag_and_drop_by_offset(minimum_slider,70,0).perform()
action.drag_and_drop_by_offset(maximum_slider,-30,0).perform()
time.sleep(2)
print("Location of the slide after moving....")
print(minimum_slider.location)#
print(maximum_slider.location)#

print(input("Press enter to close the browser"))



