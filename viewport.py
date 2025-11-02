from selenium import webdriver

browser = webdriver.Firefox()
browser.maximize_window()
browser.get("https://www.google.com/")
browser.set_window_size(412,915)