from selenium import webdriver
from selenium.webdriver.common.by import By
import requests

url = "https://the-internet.herokuapp.com/broken_images"
browser = webdriver.Firefox()
browser.maximize_window()
browser.get(url)

images = browser.find_elements(By.TAG_NAME, "img")
broken_images = []

for image in images:
    src = image.get_attribute("src")
    response = requests.get(src)

    if response.status_code != 200:
        broken_images.append(src)
        print('broken image found')

if broken_images:
    for images in broken_images:
        print(images)
else:
    print("no broken images found")