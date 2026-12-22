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

#approach 1: direct way to enter the date
# date=driver.find_element(By.XPATH,"//input[@id='datepicker']")
# date.send_keys("12/14/2026")
# date.send_keys(keys.Keys.ENTER)
# time.sleep(2)

#Approach2:
year="2026"
month="March"
date="21"

driver.find_element(By.XPATH,"//input[@id='datepicker']").click()

while True:
    mon=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']").text
    yr = driver.find_element(By.XPATH, "//span[@class='ui-datepicker-year']").text
    if mon ==month and yr==year:
        break
    else:
        # next arrow(next month/year selection
        #driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div'']/div/a[2]/span").click()#next arrow(next month/year selection

        # Previous arrow(previous month/year selection
        driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div']/div/a[1]").click()  # Previous arrow(previous  month/year selection
        #time.sleep(1)

#Select date:
#Get all the dates fro the caender table
dates = driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']/tbody/tr/td/a")

for ele in dates:
    if ele.text == date:
        ele.click()
        break
print(input("Press enter to close the browser..."))

