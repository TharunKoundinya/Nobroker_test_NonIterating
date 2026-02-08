from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import time


class HomePage:
    URL = "https://www.nobroker.in"

    BUY_BUTTON = (By.XPATH, "//div[text()='Buy']")
    city_name = (By.ID, "searchCity")
    city_select = (By.XPATH, "//div[contains(@class,'nb-select__option') and normalize-space()='{}']")
    locality_input = (By.ID, "listPageSearchLocality")
    search_btn = (By.XPATH, "//button[contains(@class,'prop-search-button')]")
    full_house = (By.XPATH, "//label[normalize-space()='Full House']")

    def __init__(self, driver):
        self.driver = driver
        self.actions = ActionChains(driver)
        self.wait = WebDriverWait(driver, 20)

    def load(self):
        self.driver.get(self.URL)

    def click_buy(self):
        self.wait.until(EC.element_to_be_clickable(self.BUY_BUTTON)).click()

    def select_city(self, city):
        city_input = self.wait.until(EC.element_to_be_clickable(self.city_name))
        city_input.click()
        time.sleep(1)

        xpath_tpl = self.city_select[1]
        xpath = xpath_tpl.format(city)
        city_option = (self.city_select[0], xpath)

        self.wait.until(EC.element_to_be_clickable(city_option)).click()

    def select_locality(self, locality):
        loc = self.wait.until(EC.element_to_be_clickable(self.locality_input))
        loc.send_keys(locality)
        time.sleep(1)
        loc.send_keys(Keys.ARROW_DOWN)
        loc.send_keys(Keys.ENTER)

    def select_full_house(self):
        self.wait.until(EC.element_to_be_clickable(self.full_house)).click()

    def click_search(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.search_btn))
        self.driver.execute_script("arguments[0].click();", btn)

    # ---------- FILTER SECTION ----------
    def apply_filters(self, bhk, min_price=None, max_price=None,
                      furnishing=None, parking=None, property_type=None):

        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.common.action_chains import ActionChains

        wait = WebDriverWait(self.driver, 40)

        # wait filters panel visible
        wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(@class,'nb__39G_b')]"))
        )

        # ---------- BHK ----------
        bhk_number = ''.join(filter(str.isdigit, str(bhk)))
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//div[@name='appartment{bhk_number}BHK']")
            )
        ).click()

        # ---------- PRICE SLIDER ----------
        slider_min = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "rc-slider-handle-1"))
        )
        slider_max = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "rc-slider-handle-2"))
        )

        actions = ActionChains(self.driver)

        if min_price:
            actions.click_and_hold(slider_min).move_by_offset(30, 0).release().perform()

        if max_price:
            actions.click_and_hold(slider_max).move_by_offset(-30, 0).release().perform()

        # ---------- PROPERTY STATUS ----------
        try:
            wait.until(
                EC.element_to_be_clickable((By.ID, "prop_status_1"))
            ).click()
        except:
            pass

        # ---------- FURNISHING ----------
        if furnishing:
            wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, f"//span[contains(text(),'{furnishing}')]")
                )
            ).click()

        # ---------- PARKING ----------
        if parking:
            wait.until(
                EC.element_to_be_clickable((By.ID, "parking_2_wheeler"))
            ).click()

        # ---------- PROPERTY TYPE ----------
        if property_type:
            wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, f"//span[contains(text(),'{property_type}')]")
                )
            ).click()

    # ---------- OPEN FIRST PROPERTY ----------
    def open_first_property_owner(self):
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        wait = WebDriverWait(self.driver, 40)

        # wait for ANY property card (stable locator)
        cards = wait.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//div[contains(@class,'overflow-hidden')]")
            )
        )

        first_card = cards[0]

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            first_card
        )

        owner_btn = first_card.find_element(
            By.XPATH,
            ".//button[contains(.,'Owner')]"
        )

        wait.until(EC.element_to_be_clickable(owner_btn)).click()


