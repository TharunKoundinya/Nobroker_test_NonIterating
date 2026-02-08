import time
import allure
from utils.excel_utils import ExcelUtils
from pages.nobroker_buy_page import HomePage


@allure.epic("NoBroker")
@allure.feature("Rent Module")
@allure.story("Buy search using Excel data")
def test_rent_from_excel(driver):

    data = ExcelUtils.get_customer_data("testdata/search_data.xlsx", "Sheet1")

    home_page = HomePage(driver)
    home_page.load()
    time.sleep(5)

    for row in data:

        # unpack ALL Excel values
        city, localities, bhk, min_price, max_price, furnishing, parking, property_type = row

        with allure.step(f"Search rent in {city} - {localities} - {bhk} BHK"):

            home_page.click_buy()
            time.sleep(5)

            home_page.select_city(city)
            time.sleep(5)

            home_page.select_full_house()
            time.sleep(5)

            for locality in localities:
                home_page.select_locality(locality)
                time.sleep(3)

            home_page.click_search()
            time.sleep(5)

            # apply ALL filters from Excel
            home_page.apply_filters(
                bhk,
                min_price,
                max_price,
                furnishing,
                parking,
                property_type
            )

            time.sleep(2)

            home_page.open_first_property_owner()

    driver.quit()
