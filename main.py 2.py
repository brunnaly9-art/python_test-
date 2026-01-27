from selenium import webdriver
from selenium.webdriver.common.by import By
from pages import UrbanRoutesPage


class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        # não modifique, pois precisamos do registro adicional habilitado para recuperar o código de confirmação do telefone
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome(desired_capabilities=capabilities)
        cls.page = UrbanRoutesPage(cls.driver)  # ← ADICIONADO

    def test_set_route(self):
        self.page.set_address("East 2nd Street, 601, Austin, TX 78702, EUA para 1300 1st St, Austin, TX 78704, EUA")

    def test_select_comfort_rate(self):
        self.page.select_comfort_tariff()

    def test_fill_phone_number(self):
        self.page.fill_phone_number("+1 123 123 12 12")

    def test_add_credit_card(self):
        self.page.add_credit_card("1234 5678 9100 0000", "111")

    def test_write_message_for_driver(self):
        self.page.add_comment("Mude a música, por favor")

    def test_order_blanket_and_tissues(self):
        self.page.request_blanket_and_napkins()
        self.page.extras_are_selected()

    def test_order_ice_cream(self):
        self.page.order_ice_creams(2)
        self.page.ice_cream_quantity_is(2)

    def test_call_taxi(self):
        self.page.order_taxi()
        self.page.search_modal_is_visible()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()