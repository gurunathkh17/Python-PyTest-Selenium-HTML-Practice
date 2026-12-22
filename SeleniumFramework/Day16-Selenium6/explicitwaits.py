from selenium import webdriver
from selenium import webdriver
from selenium.common import NoSuchElementException, ElementNotVisibleException, ElementNotSelectableException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
import time

driver=webdriver.Chrome()
driver.get("https://www.google.com/")
driver.maximize_window()
time.sleep(3)
#explicit wait():
#explicit wait works based on the condition
#wait=WebDriverWait(driver,10) #explicit wait declaration
wait=WebDriverWait(driver,10,ignored_exceptions=[NoSuchElementException,ElementNotVisibleException,ElementNotSelectableException,Exception]) #exceptions are autometicaly handled in explicit wait



searchBox=driver.find_element(By.NAME,"q")
searchBox.send_keys("Selenium")
searchBox.submit()

searchLink = wait.until(EC.presence_of_element_located((By.XPATH,"(//h3[text()='Selenium'])[1]")))
searchLink.click()
time.sleep(3)
