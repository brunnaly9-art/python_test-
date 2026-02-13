from selenium import webdriver
from selenium.webdriver.common.by import By
from pages import UrbanRoutesPage
import helpers
import data
import time


class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        # não modifique, pois precisamos do registro adicional habilitado para recuperar o código de confirmação do telefone
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome(desired_capabilities=capabilities)
        cls.page = UrbanRoutesPage(cls.driver)  # ← ADICIONADO
        cls.driver.get(data.URBAN_ROUTES_URL)
        
    
    def test_is_url_reachable(self):
        assert helpers.is_url_reachable(data.URBAN_ROUTES_URL) == True 

    def test_set_route(self):
        self.page.set_address(data.ADDRESS_FROM, data.ADDRESS_TO)
        self.page.address_is_set(data.ADDRESS_FROM, data.ADDRESS_TO)
        
        assert self.page.flash_is_active() == True 
        
        self.page.click_call_taxi_button()
        
        if not self.page.is_comfort_tariff_selected():                   
            self.page.select_comfort_tariff()
        assert self.page.is_comfort_tariff_selected() == True
              
        self.page.click_phone_button()
        self.page.fill_phone_number(data.PHONE_NUMBER)

        self.page.add_credit_card(data.CARD_NUMBER, data.CARD_CODE)
        
        self.page.add_comment(data.MESSAGE_FOR_DRIVER)

        self.page.request_blanket_and_napkins()
        self.page.extras_are_selected()

        self.page.order_ice_creams(2)
        self.page.ice_cream_quantity_is(2)

        self.page.click_order_button()
        assert self.page.is_search_modal_visible() == True
        time.sleep(5000)


    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
