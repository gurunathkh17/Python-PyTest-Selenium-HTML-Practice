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
driver.get("https://the-internet.herokuapp.com/iframe")
driver.maximize_window()
time.sleep(2)

#below element present in one frame
frame1 = driver.find_element(By.XPATH,"//h3[text()='An iFrame containing the TinyMCE WYSIWYG Editor']")
print(frame1.text)
time.sleep(2)

#Switch the driver to frame2 to identify the lement from the other frame
driver.switch_to.frame("mce_0_ifr")

#below element is present in another frame
#below element will not identify until we switch our driver to frame2
frame2 = driver.find_element(By.XPATH,"//p[normalize-space()='Your content goes here.']")
frame2.click()
frame2.send_keys("this is frame2 and driver is currently focuig on this frame2")
time.sleep(2)
'''
driver.find_element(By.XPATH,"//span[text()='File']").click() # throws an exception as this element is outside frame2
#and the driver is curenlty fouing on frame2 so to work on this eleent we have to switch back to main page or where this specific element is present
'''

#switch back to main page
driver.switch_to.default_content()
driver.find_element(By.XPATH,"//span[text()='File']").click()
time.sleep(2)


