from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from helpers import retrieve_phone_code
import time


class UrbanRoutesPage:

    # ================== LOCALIZADORES ==================

    # Endereço
    ADDRESS_INPUT = (By.ID, "address")

    # Tarifa
    COMFORT_TARIFF = (By.XPATH, "//div[text()='Comfort']")
    COMFORT_SELECTED = (By.XPATH, "//div[contains(@class,'active') and text()='Comfort']")

    # Telefone
    PHONE_INPUT = (By.ID, "phone")
    SMS_CODE_INPUT = (By.ID, "code")

    # Cartão
    ADD_CARD_BUTTON = (By.CLASS_NAME, "add-card")
    CARD_NUMBER_INPUT = (By.ID, "number")
    CARD_CVV_INPUT = (By.ID, "code")
    CONFIRM_CARD_BUTTON = (By.XPATH, "//button[text()='Adicionar']")

    # Comentário
    COMMENT_INPUT = (By.ID, "comment")

    # Extras
    BLANKET_BUTTON = (By.ID, "blanket")
    BLANKET_SELECTED = (By.XPATH, "//div[@id='blanket' and contains(@class,'active')]")

    NAPKINS_BUTTON = (By.ID, "napkins")
    NAPKINS_SELECTED = (By.XPATH, "//div[@id='napkins' and contains(@class,'active')]")

    # Sorvetes
    ICE_CREAM_PLUS = (By.ID, "icecream-plus")
    ICE_CREAM_COUNTER = (By.ID, "icecream-count")

    # Pedido
    ORDER_BUTTON = (By.ID, "order-taxi")
    SEARCH_MODAL = (By.ID, "searching-modal")

    # ================== CONSTRUTOR ==================
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ================== MÉTODOS ==================

    def set_address(self, address):
        self.driver.find_element(*self.ADDRESS_INPUT).send_keys(address)

    def select_comfort_tariff(self):
        if not self.driver.find_elements(*self.COMFORT_SELECTED):
            self.driver.find_element(*self.COMFORT_TARIFF).click()

    def fill_phone_number(self, phone):
        self.driver.find_element(*self.PHONE_INPUT).send_keys(phone)
        code = retrieve_phone_code(self.driver)
        self.driver.find_element(*self.SMS_CODE_INPUT).send_keys(code)

    def add_credit_card(self, card_number, cvv):
        self.driver.find_element(*self.ADD_CARD_BUTTON).click()
        self.driver.find_element(*self.CARD_NUMBER_INPUT).send_keys(card_number)

        cvv_input = self.driver.find_element(*self.CARD_CVV_INPUT)
        cvv_input.send_keys(cvv)
        cvv_input.send_keys(Keys.TAB)

        self.driver.find_element(*self.CONFIRM_CARD_BUTTON).click()

    def add_comment(self, comment):
        self.driver.find_element(*self.COMMENT_INPUT).send_keys(comment)

    def request_blanket_and_napkins(self):
        self.driver.find_element(*self.BLANKET_BUTTON).click()
        self.driver.find_element(*self.NAPKINS_BUTTON).click()

    def extras_are_selected(self):
        assert self.driver.find_element(*self.BLANKET_SELECTED).is_displayed()
        assert self.driver.find_element(*self.NAPKINS_SELECTED).is_displayed()

    # 🔁 Loop corretamente no Page Object
    def order_ice_creams(self, quantity):
        for _ in range(quantity):
            self.driver.find_element(*self.ICE_CREAM_PLUS).click()

    def ice_cream_quantity_is(self, expected):
        counter = self.driver.find_element(*self.ICE_CREAM_COUNTER).text
        assert counter == str(expected)

    def order_taxi(self):
        self.driver.find_element(*self.ORDER_BUTTON).click()

    def search_modal_is_visible(self):
        time.sleep(2)
        assert self.driver.find_element(*self.SEARCH_MODAL).is_displayed()
