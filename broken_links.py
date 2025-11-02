from selenium import webdriver
from selenium.webdriver.common.by import By
import requests

browser = webdriver.Firefox()

url = "https://jqueryui.com/"

browser.get(url)
browser.maximize_window()

all_links = browser.find_elements(By.TAG_NAME, "a")

for link in all_links:
    tag = link.get_attribute("href")
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(tag, headers, timeout=10, verify=False)
    if response.status_code >= 400:
        print(f"{tag} is broken, response {response.status_code}")
    else:
        print("no error")
browser.quit()