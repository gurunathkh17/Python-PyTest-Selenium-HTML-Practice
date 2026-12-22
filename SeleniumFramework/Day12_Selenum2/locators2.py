from selenium import webdriver
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
import time

#Locator: CSS_SELECTORS

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
driver.maximize_window()

#Locator: CSS_SELECTORS
#tag & id : syntax->tagame#valueOfId -> here tagname is optional but # should be there

# driver.find_element(By.CSS_SELECTOR,"input#_R_1h6kqtmappb6amH1_").send_keys("abc")
# time.sleep(3)
#tagame#valueOfId ->without tagname-> here tagname is optional but # should be there
# driver.find_element(By.CSS_SELECTOR,"#_R_1h6kqtmappb6amH1_").send_keys("abc")
# time.sleep(3)

#Locator: CSS_SELECTORS
#tag & classname : syntax->tagame.valueOfclassname -> here tagname is optional but . should be there
# driver.find_element(By.CSS_SELECTOR,"input.x1i10hfl.xggy1nq.xtpw4lu.x1tutvks.x1s3xk63.x1s07b3s.x1a2a7pz.xjbqb8w.x1v8p93f.x1o3jo1z.x16stqrj.xv5lvn5.x1ejq31n.x18oe1m7.x1sy0etr.xstzfhl.x972fbf.x10w94by.x1qhh985.x14e42zd.x9f619.xzsf02u.x1sfh74k.x1lliihq.x15h3p50.x10emqs4.x3fqe8q.x1vr9vpq.x1iyjqo2.x10d0gm4.x1p97g3g.x1fhayk4.xmtqnhx.x16wdlz0.x3cjxhe.x11ig0mb.xe9ewy2.x11lt19s.xeuugli.xgmu6d7.xlyipyv.x1quw8ve.xx0ingd.x1hcrkkg.xfvqz1d.x12vv892.x1hu168l.xttzon8.x1x1zemo.x1y44fgy.xdzva22.xs8nzd4.x1fzehxr.xha3pab").send_keys("abc@gmail.com")
# time.sleep(3)

#without tagname
# driver.find_element(By.CSS_SELECTOR,".x1i10hfl.xggy1nq.xtpw4lu.x1tutvks.x1s3xk63.x1s07b3s.x1a2a7pz.xjbqb8w.x1v8p93f.x1o3jo1z.x16stqrj.xv5lvn5.x1ejq31n.x18oe1m7.x1sy0etr.xstzfhl.x972fbf.x10w94by.x1qhh985.x14e42zd.x9f619.xzsf02u.x1sfh74k.x1lliihq.x15h3p50.x10emqs4.x3fqe8q.x1vr9vpq.x1iyjqo2.x10d0gm4.x1p97g3g.x1fhayk4.xmtqnhx.x16wdlz0.x3cjxhe.x11ig0mb.xe9ewy2.x11lt19s.xeuugli.xgmu6d7.xlyipyv.x1quw8ve.xx0ingd.x1hcrkkg.xfvqz1d.x12vv892.x1hu168l.xttzon8.x1x1zemo.x1y44fgy.xdzva22.xs8nzd4.x1fzehxr.xha3pab").send_keys("abc@gmail.com")
# time.sleep(3)

#Tag and attribute combination
# driver.find_element(By.CSS_SELECTOR,"input[aria-invalid=false]").send_keys("abc")
# time.sleep(3)

#Tag, class and attribute combination
driver.find_element(By.CSS_SELECTOR,"input.x1i10hfl.xggy1nq.xtpw4lu.x1tutvks.x1s3xk63.x1s07b3s.x1a2a7pz.xjbqb8w.x1v8p93f.x1o3jo1z.x16stqrj.xv5lvn5.x1ejq31n.x18oe1m7.x1sy0etr.xstzfhl.x972fbf.x10w94by.x1qhh985.x14e42zd.x9f619.xzsf02u.x1sfh74k.x1lliihq.x15h3p50.x10emqs4.x3fqe8q.x1vr9vpq.x1iyjqo2.x10d0gm4.x1p97g3g.x1fhayk4.xmtqnhx.x16wdlz0.x3cjxhe.x11ig0mb.xe9ewy2.x11lt19s.xeuugli.xgmu6d7.xlyipyv.x1quw8ve.xx0ingd.x1hcrkkg.xfvqz1d.x12vv892.x1hu168l.xttzon8.x1x1zemo.x1y44fgy.xdzva22.xs8nzd4.x1fzehxr.xha3pab[aria-invalid=false]").send_keys("guru@gmail.com")
time.sleep(3)
