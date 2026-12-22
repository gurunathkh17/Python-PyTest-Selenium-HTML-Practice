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
driver.get("https://text-compare.com/")
driver.maximize_window()
time.sleep(2)


#Keyboar actions to do
#ctrl+A
#ctrl+C
#tab
#ctrl+V

input1=driver.find_element(By.XPATH,"//textarea[@id='inputText1']")
input2=driver.find_element(By.XPATH,"//textarea[@id='inputText2']")
input1.send_keys("Guru")

action = ActionChains(driver)
#input1->select CTRL+A
action.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
time.sleep(2)

#input1 - > Ctrl+C
action.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
time.sleep(2)

#move to next tab by pressing Tab key
action.send_keys(Keys.TAB).perform()

#input2 -> Ctrl+V
action.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()

time.sleep(2)
print(input("Press enter to close the browser"))


