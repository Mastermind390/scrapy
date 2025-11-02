from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Firefox()
browser.get("https://the-internet.herokuapp.com/iframe")

frame = browser.find_element(By.ID, "mce_0_ifr")
browser.switch_to.frame(frame)

text_editor = browser.find_element(By.ID, "tinymce")
text_editor.clear()
text_editor.send_keys("This is selenium tutorial")
time.sleep(10)