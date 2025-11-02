from selenium import webdriver
from selenium.webdriver.common.by import By
import requests

browser = webdriver.Firefox()
browser.maximize_window()
browser.get("https://selenium.dev/")
browser.switch_to.new_window()
browser.get("https://playwright.dev/")
number_of_tabs = browser.window_handles
print(number_of_tabs)
tab_values = browser.window_handles
print(tab_values)
current_tab = browser.current_window_handle
print(current_tab)

