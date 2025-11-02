from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.get("https://the-internet.herokuapp.com/checkboxes")
checkboxes = browser.find_element(By.XPATH, "//form[@id='checkboxes']/input[2]").click()
print(checkboxes)
