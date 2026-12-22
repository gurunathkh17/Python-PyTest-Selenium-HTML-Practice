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
driver.get("https://money.rediff.com/gainers/nse/daily/groupall")
driver.maximize_window()
time.sleep(2)
#self element
# text_msg=driver.find_element(By.XPATH,"//a[text()='Vikram Solar']/self::a").text #text()->used to get the text of an element
# print(text_msg)

#parent element
# text_msg=driver.find_element(By.XPATH,"//a[text()='Vikram Solar']/parent::td").text #text()->used to get the text of an element
# print(text_msg)

# #child element
# childs=driver.find_elements(By.XPATH,"//a[text()='Vikram Solar']/ancestor::tr/child::td")
# print(len(childs)) # returns 5 child elements which are present under the given ancestor

# #ancestor elements
# text_msg=driver.find_element(By.XPATH,"//a[text()='Vikram Solar']/ancestor::tr").text #text()->used to get the text of an element
# print(text_msg) #here tr as no text so i this case all the childs data/text will be return as text when we print ancestor text even though the ancestor doe has a text in it

# #decendant elements
# descendants=driver.find_elements(By.XPATH,"//a[text()='Vikram Solar']/ancestor::tr/descendant::*")
# print("Total number of descendants: ",len(descendants))
#
# #following elements
# following=driver.find_elements(By.XPATH,"//a[text()='Vikram Solar']/ancestor::tr/following::*")
# print("Total number of followings: ",len(following))

# # #following-sibling elements
# time.sleep(3)
# following_siblings=driver.find_elements(By.XPATH,"//a[text()='Vikram Solar']/ancestor::tr/following-sibling::*")
# print("Total number of following_siblings: ",len(following_siblings))

# #preceding elements
# time.sleep(3)
# preceding=driver.find_elements(By.XPATH,"//a[contains(text(),'Vikram Solar')]/ancestor::tr/preceding::*")
# print("Total number of preceding: ",len(preceding))

# #preceding-sibling elements
time.sleep(15)
preceding_sibling=driver.find_elements(By.XPATH,"//a[contains(text(),'Vikram Solar')]/ancestor::tr/preceding-sibling::tr")
print("Total number of preceding_sibling: ",len(preceding_sibling))

