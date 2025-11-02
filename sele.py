from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re

username = '9021734370'
password = 'Olaniyan1234'
login_url = 'https://www.sportybet.com/ng/'

browser = webdriver.Firefox()
browser.maximize_window()
browser.get(login_url)

username_field = browser.find_element(By.NAME, 'phone')
password_field = browser.find_element(By.NAME, 'psd')

username_field.send_keys(username)
password_field.send_keys(password)

login_button = browser.find_element(By.NAME, "logIn")

login_button.click()

balance = WebDriverWait(browser, 15).until(
    EC.visibility_of_element_located((By.XPATH, "//span[@id='j_balance']"))
)
print(balance.text)

game_section_click = WebDriverWait(browser, 10).until(
    EC.visibility_of_element_located((By.ID, "header_nav_games"))
)
game_section_click.click()

frame = WebDriverWait(browser, 10).until(
    EC.visibility_of_element_located((By.ID, "games-lobby"))
)
browser.switch_to.frame(frame)

flip_da_coin = WebDriverWait(browser, 10).until(
    EC.visibility_of_element_located((By.ID, "game_item29"))
)

flip_da_coin.click()

browser.switch_to.default_content()

game_frame = WebDriverWait(browser, 10).until(
    EC.visibility_of_element_located((By.ID,  "games-lobby"))
)

browser.switch_to.frame(game_frame)


skip = WebDriverWait(browser, 15).until(
    EC.visibility_of_element_located((By.XPATH, "//span[@data-cms-key='on_board_skip']"))
)

if skip:
    browser.execute_script("arguments[0].scrollIntoView(true);", skip)
    skip.click()

one_click_experience = WebDriverWait(browser, 15).until(
    EC.visibility_of_element_located((By.XPATH, "//button[normalize-space()='Yes']"))
)

if one_click_experience:
    print("there is one bet experience dialog")
    one_click_experience.click()
    print("one click bet experience clicked")

time.sleep(3)
browser.switch_to.default_content()
browser.execute_script("window.scrollTo(0, 0);")
browser.switch_to.frame(game_frame)


bet_amount_container = WebDriverWait(browser, 20).until(
    EC.visibility_of_element_located((By.XPATH, "(//div[@class='bet-amount-field-input m-0 p-0 text-center small-fonts'])[1]"))
)
display_bet_amount = bet_amount_container.text.split()[1]

bought_down_balance = WebDriverWait(browser, 20).until(
    EC.visibility_of_element_located((By.XPATH, "//div[@class='align-content-center d-flex justify-content-center sg-wallet']"))
)
browser.execute_script("arguments[0].scrollIntoView(false);", bought_down_balance)
print(bought_down_balance.text.split()[1])

minimum_stake = WebDriverWait(browser, 20).until(
    EC.visibility_of_element_located((By.XPATH, "//div[@class='min-max-text pl-1 pr-2 text-center col']//div[@class='fancy_fill flex-column min-max-container']"))
)

minimum_stake.click()

plus_button = WebDriverWait(browser, 20).until(
    EC.visibility_of_element_located((By.XPATH, "//div[@class='align-items-center d-flex justify-content-center no-gutters no-gutters col-2']"))
)

# plus_button.click()

result_container = browser.find_element(By.XPATH, "//div[@class='result-previouse-draw-group']")


head_button = WebDriverWait(browser, 20).until(
    EC.visibility_of_element_located((By.XPATH, "//div[@class='action-button col head-btn single-round-btn py-2']"))
)

tail_button = WebDriverWait(browser, 20).until(
    EC.visibility_of_element_located((By.XPATH, "//div[@class='action-button col tail-btn single-round-btn py-2']"))
)

game_started = False


disable_button = False

while True:
    time.sleep(5)
    progress_bar = browser.find_element(By.XPATH, "//div[@class='waiting-progress-bar']//div[@role='progressbar']")
    progess_bar_value  = int(progress_bar.get_attribute("aria-valuenow"))

    progress_seconds = browser.find_element(By.XPATH, "//div[@class='waiting-progress-bar']//div[@class='progress']")


    wallet_balance = browser.find_element(By.XPATH, "//div[@class='align-content-center d-flex justify-content-center sg-wallet']")

    play_balance =  float(wallet_balance.text.split()[1].replace(",", ""))

    bet_amount = browser.find_element(By.XPATH, "(//div[@class='bet-amount-field-input m-0 p-0 text-center small-fonts'])[1]").text

    cleaned_bet_balance = float(bet_amount.split()[1].replace(",", ""))

    
    if play_balance >= cleaned_bet_balance:
        if progess_bar_value == 0:
            head_button.click()
            print("head click")
            all_children = result_container.find_elements(By.XPATH, ".//*")
            result = all_children[0].text
            is_result = result == "H"
            not_result = result == "T" or result == ""
            # print(len(all_children))
            print(result)
            if is_result:
                print(f"result: {result}")
                minimum_stake.click()
                time.sleep(2)
                head_button.click()
                print(f"minimum button clicked")

            if not_result:
                print(f"result: {result}")
                plus_button.click()
                time.sleep(2)
                head_button.click()
                print(f"plus button clicked")


            
            

        
    






























# //div[@class='align-items-center d-flex justify-content-center no-gutters no-gutters col-2']
# //div[@class='align-items-center d-flex justify-content-center no-gutters no-gutters col-2']






# //div[@class='min-max-text pl-1 pr-2 text-center col']//div[@class='fancy_fill flex-column min-max-container']

# stake_amount = 10
# bet_amount = bet_amount_container.text
# get_bet_amount_figure = bet_amount.split()[1]
# print(get_bet_amount_figure)
# get_bet_amount_figure = stake_amount
# browser.execute_script("arguments[0].innerText = `Bet ${stake_amount}`;", bet_amount_container)

# bet_amount_container.send_keys(get_bet_amount_figure)


# print(bet_amount.text)


