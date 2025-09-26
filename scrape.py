from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import requests
url="https://callink.berkeley.edu/organizations"
driver = webdriver.Chrome() # Ensure ChromeDriver is installed and in PAT\
driver.get(url)
btn=driver.find_element(By.TAG_NAME,"button")
for i in range(200):
    try:
        btn.click()
        time.sleep(2)
    except:
        time.sleep(2)
        break
html=driver.page_source
driver.quit()
with open("scraped.html","w") as f:
    f.write(html)

