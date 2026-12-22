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

ops=webdriver.ChromeOptions()
driver=webdriver.Chrome(options=ops)
driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.maximize_window()
time.sleep(2)

driver.find_element(By.ID,"product_549").click()
time.sleep(2)
driver.find_element(By.ID,"select2-billing_country-container").click()
time.sleep(2)
countriesList=driver.find_elements(By.XPATH,"//ul[@id='select2-billing_country-results']/li")
print(len(countriesList))


for country in countriesList:
    if country.text=='Iran':
        country.click()
        break

print(input("Press enter to close the browser..."))


