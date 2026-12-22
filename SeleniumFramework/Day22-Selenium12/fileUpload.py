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
driver.get("https://testautomationpractice.blogspot.com/#")
driver.maximize_window()
time.sleep(2)

file_upload=driver.find_element(By.ID,"singleFileInput")
# file_upload.click()
file_upload.send_keys("C:/Users/HOME/Downloads/867-Article Text-2420-1-10-20240722.pdf")

driver.find_element(By.XPATH,"//button[text()='Upload Single File']").click()
expected_singleFileStatus = ""
actual_singleFileStatus=driver.find_element(By.ID,"singleFileStatus").text
if expected_singleFileStatus != actual_singleFileStatus:
    print("File uploaded successfully")
print(input("Press enter to close the browser..."))

