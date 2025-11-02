from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

browser = webdriver.Firefox()
url = "https://the-internet.herokuapp.com/dropdown"
browser.get(url)

dropdown = browser.find_element(By.ID,"dropdown")
select = Select(dropdown)
target_value = "Option 2"

for option in select.options:
    if option.text == target_value:
        option.click()
        print(f"{target_value} found in options and selected")
        break
    else:
        print(f"{target_value} not found in options")


# select.select_by_value("2")
# option_count = len(select.options)
# dropdown = browser.find_element(By.XPATH,"//select[@id='dropdown']")
# print(option_count)