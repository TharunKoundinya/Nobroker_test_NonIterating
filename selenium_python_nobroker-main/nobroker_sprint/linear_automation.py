import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("https://www.nobroker.in/")
driver.maximize_window()
buy_xpath='//*[@id="app"]/div/div/div[2]/div[3]/div[1]'
buy_input=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH, buy_xpath)))
buy_input.click()
time.sleep(2)
actions = ActionChains(driver)
#location
location_input=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.ID, "  searchCity")))
location_input.click()
#selecting Hyderabad
hyderabad_option=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH, "//div[contains(@class,'nb-select__option') and normalize-space()='Hyderabad']")))
driver.execute_script("arguments[0].scrollIntoView(true);",hyderabad_option)
driver.execute_script("arguments[0].click();",hyderabad_option)
time.sleep(5)
#search error
search_button=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'prop-search-button')]")))
search_button.click()
print("please select a locality within Hyderabad")
time.sleep(2)

full_house=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH, "//label[normalize-space()='Full House']")))
full_house.click()
time.sleep(2)
#serch city to buy
search_city=WebDriverWait(driver,10).until(EC.presence_of_element_located((By.ID, "listPageSearchLocality")))
search_city.send_keys('kokapet')
time.sleep(1)
search_city.send_keys(Keys.ARROW_DOWN)
search_city.send_keys(Keys.ENTER)
time.sleep(2)
#selecting options full house

#again search after enterning city
search_button=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'prop-search-button')]")))
search_button.click()
time.sleep(2)
#driver.execute_script("arguments[0].click();",city_select)
#type of house or flat
bhk_type=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH, "//div[@name='appartment2BHK']")))
bhk_type.click()
driver.execute_script("arguments[0].scrollIntoView(true);",bhk_type)
time.sleep(2)

# WebDriverWait(driver,10).until(EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'nb-chip')]")))
# add_more=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH, "//input[contains(@placeholder, 'Add more")))
# add_more.click()
# time.sleep(2)
# add_more.send_keys("Gachibowli")
# time.sleep(1)
# add_more.send_keys(Keys.ARROW_DOWN)
# add_more.send_keys(Keys.ENTER)
# time.sleep(2)

# time.sleep(5)
money_slider=WebDriverWait(driver,10).until(EC.presence_of_element_located((By.XPATH, "//div[contains(@class,'rc-slider-handle-2')]")))
ActionChains(driver).click_and_hold(money_slider).move_by_offset(-80,0).release().perform()
time.sleep(5)

property_status=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.ID, 'prop_status_1')))
property_status.click()
time.sleep(2)
furnished_type=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.ID, 'furnishingSemi')))
furnished_type.click()
time.sleep(2)

property_type=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.ID, 'apartment')))
property_type.click()
driver.execute_script("arguments[0].scrollIntoView(true);",property_type)
time.sleep(2)

room_type=WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.ID, 'roomType')))
room_type.click()
time.sleep(5)
driver.quit()
