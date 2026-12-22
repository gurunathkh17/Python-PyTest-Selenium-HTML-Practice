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
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(3)
driver.implicitly_wait(10)

drpCountryele = driver.find_element(By.XPATH,"//select[@id='country' and @class='form-control']")
drpCountry=Select(drpCountryele)
# drpCountry.select_by_visible_text("Canada")#select by visible text
# time.sleep(3)
# drpCountry.select_by_value("uk")#select by value
# time.sleep(3)
# drpCountry.select_by_index(3)#select based on index value
# time.sleep(3)


#Capture all the elements fro dropdown
# all_option_values = drpCountry.options #options keyword returns all the dropdown values
# print("Total number of options present under the dropdown:", len(all_option_values))
# #print all the droppwn values
# #using for loop
# for option in all_option_values:
#     print(option.text)

all_option_values = drpCountry.options  # options keyword returns all the dropdown values
for option in all_option_values:
    if option.text=="Canada":
        option.click()
        break
time.sleep(2)


