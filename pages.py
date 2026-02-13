from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from helpers import retrieve_phone_code
import time


class UrbanRoutesPage:

    # ================== LOCALIZADORES ==================

    # Endereço
    ADDRESS_FROM = (By.ID, "from")
    ADDRESS_TO = (By.ID, "to")

    # Tarifa
    CALL_TAXI_BUTTON = (By.XPATH, "//button[text()='Chamar um táxi']")
    # Modelo
    FLASH_ACTIVE = (By.XPATH, "//div[contains(@class, 'active') and text()='Flash']")
    COMFORT_TARIFF_CARD = (By.XPATH, "//div[contains(@class, 'tcard') and .//div[text()='Comfort']]")

    # Telefone
    PHONE_BUTTON = (By.XPATH, "//div[text()='Número de telefone']")
    PHONE_INPUT = (By.ID, "phone")
    NEXT_BUTTON_PHONE = (By.XPATH, "//button[text()='Próximo']")
    SMS_CODE_INPUT = (By.ID, "code")
    CONFIRM_BUTTON_PHONE = (By.XPATH, "//button[text()='Confirmar']")

    # Pagamento
    PAYMENT_METHOD_BUTTON = (By.CLASS_NAME, "pp-button")
    ADD_CARD_ROW = (By.XPATH, "//div[text()='Adicionar cartão']")
    CARD_NUMBER_INPUT = (By.ID, "number")
    CARD_CVV_INPUT = (By.NAME, "code")
    CONFIRM_CARD_BUTTON = (By.XPATH, "//button[text()='Adicionar']")
    CLOSE_PAYMENT_MODAL = (By.XPATH, "//div[@class='payment-picker open']//button[@class='close-button section-close']")

    # Comentário
    COMMENT_INPUT = (By.ID, "comment")

    # Extras
    BLANKET_SWITCH = (By.XPATH, "//div[text()='Cobertor e lençóis']/following-sibling::div//span[contains(@class, 'slider')]")
    BLANKET_CHECKBOX = (By.XPATH, "//div[text()='Cobertor e lençóis']/following-sibling::div//input[@class='switch-input']")

    # Sorvetes
    ICE_CREAM_PLUS = (By.XPATH, "//div[text()='Sorvete']/parent::div//div[text()='+']")
    ICE_CREAM_COUNTER = (By.XPATH, "//div[text()='Sorvete']/parent::div//div[@class='counter-value']")

    # Pedido
    ORDER_BUTTON = (By.XPATH, "//span[text()='Pedir']/parent::button")
    SEARCH_MODAL = (By.CLASS_NAME, "order-body")
        
    PERSONAL_OPTION_LOCATOR = (By.XPATH, '//div[text()="Personal"]')
    SCOOTER_ICON_LOCATOR = (By.XPATH, '//img[@src="/static/media/scooter.cf9bb57e.svg"]')
    SCOOTER_TEXT_LOCATOR = (By.XPATH, '//div[contains(text(),"Scooter")]')

    # ================== CONSTRUTOR ==================
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ================== MÉTODOS ==================

    def set_address(self, address_from, address_to):
        self.driver.find_element(*self.ADDRESS_FROM).send_keys(address_from)
        self.driver.find_element(*self.ADDRESS_TO).send_keys(address_to)
        self.driver.find_element(*self.ADDRESS_TO).send_keys(Keys.ENTER)

    def address_is_set(self, address_from, address_to):
        assert self.driver.find_element(*self.ADDRESS_FROM).get_attribute("value") == address_from
        assert self.driver.find_element(*self.ADDRESS_TO).get_attribute("value") == address_to

    def flash_is_active(self):
        element = self.wait.until(EC.visibility_of_element_located(self.FLASH_ACTIVE))
        return element.is_displayed()

    def select_comfort_tariff(self):    
        card = self.wait.until(EC.visibility_of_element_located((By.XPATH, "//div[text()='Comfort']")))
        card.click()

    def is_comfort_tariff_selected(self):
        card = self.driver.find_element(By.XPATH, "//div[text()='Comfort']/ancestor::div[contains(@class, 'tcard')]")
        return "active" in card.get_attribute("class")

    def click_call_taxi_button(self):
        element = self.wait.until(EC.element_to_be_clickable(self.CALL_TAXI_BUTTON))
        element.click()

    def click_phone_button(self):
        element = self.wait.until(EC.element_to_be_clickable(self.PHONE_BUTTON))
        element.click()

    def fill_phone_number(self, phone):
        self.wait.until(EC.visibility_of_element_located(self.PHONE_INPUT)).send_keys(phone)
        self.wait.until(EC.element_to_be_clickable(self.NEXT_BUTTON_PHONE)).click()
        code = retrieve_phone_code(self.driver)
        self.wait.until(EC.visibility_of_element_located(self.SMS_CODE_INPUT)).send_keys(code)
        self.wait.until(EC.element_to_be_clickable(self.CONFIRM_BUTTON_PHONE)).click()
    
    def add_credit_card(self, card_number, cvv):
        self.wait.until(EC.element_to_be_clickable(self.PAYMENT_METHOD_BUTTON)).click()
        self.wait.until(EC.element_to_be_clickable(self.ADD_CARD_ROW)).click()
        
        self.wait.until(EC.visibility_of_element_located(self.CARD_NUMBER_INPUT)).send_keys(card_number)
        cvv_field = self.wait.until(EC.visibility_of_element_located(self.CARD_CVV_INPUT))
        cvv_field.send_keys(cvv)
        cvv_field.send_keys(Keys.TAB)
        
        self.wait.until(EC.element_to_be_clickable(self.CONFIRM_CARD_BUTTON)).click()
        self.wait.until(EC.visibility_of_element_located(self.CLOSE_PAYMENT_MODAL)).click()

    def add_comment(self, comment):
        self.driver.find_element(*self.COMMENT_INPUT).send_keys(comment)

    def request_blanket_and_napkins(self):
        self.wait.until(EC.element_to_be_clickable(self.BLANKET_SWITCH)).click()

    def extras_are_selected(self):
        return self.driver.find_element(*self.BLANKET_CHECKBOX).is_selected()

    def order_ice_creams(self, quantity):
        for _ in range(quantity):
            self.wait.until(EC.element_to_be_clickable(self.ICE_CREAM_PLUS)).click()

    def ice_cream_quantity_is(self, expected):
        counter = self.driver.find_element(*self.ICE_CREAM_COUNTER).text
        assert counter == str(expected)

    def click_order_button(self):
        self.wait.until(EC.element_to_be_clickable(self.ORDER_BUTTON)).click()

    def is_search_modal_visible(self):
        # Aguarda o título "Buscar carro" estar visível dentro do modal
        return self.wait.until(EC.visibility_of_element_located((By.XPATH, "//div[text()='Buscar carro']"))).is_displayed()

    def search_modal_is_visible(self):
        # Aguarda o modal ficar visível
        modal = self.wait.until(EC.visibility_of_element_located(self.SEARCH_MODAL))
        assert modal.is_displayed()
    
    def enter_from_location(self, from_text):
        self.driver.find_element(*self.FROM_LOCATOR).send_keys(from_text)

    def enter_to_location(self, to_text):
        self.driver.find_element(*self.TO_LOCATOR).send_keys(to_text)

    def click_personal_option(self):
        self.driver.find_element(*self.PERSONAL_OPTION_LOCATOR).click()

    def click_scooter_icon(self):
        self.driver.find_element(*self.SCOOTER_ICON_LOCATOR).click()

    def get_scooter_text(self):
        return self.driver.find_element(*self.SCOOTER_TEXT_LOCATOR).text
