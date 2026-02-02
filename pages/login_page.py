from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        self.email_input = (By.CSS_SELECTOR, "input[placeholder='Enter your mail']")
        self.password_input = (By.CSS_SELECTOR, "input[type='password']")
        self.LOGIN_BTN = (By.XPATH, "//button[normalize-space()='Sign in']")
        self.ERROR_MSG = (By.CSS_SELECTOR, "p.MuiFormHelperText-root")
        self.profile_icon = (By.XPATH, "//div[@class='profile-click-icon-div']")
        self.logoutBtn = (By.CSS_SELECTOR, "div.user-avatar-menu")
        self.overlay = (By.CLASS_NAME, "MuiBackdrop-root")
        self.popup = (By.ID, "dialog-container")


    def navigate(self,url):
        self.driver.get(url)

    def enter_email(self,email):
        element = self.wait.until(EC.visibility_of_element_located(self.email_input))
        element.clear()
        element.send_keys(email)

    def enter_password(self,password):
        element = self.wait.until(EC.visibility_of_element_located(self.password_input))
        element.clear()
        element.send_keys(password)

    def click_login(self):
        try:
            button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.LOGIN_BTN))
            self.driver.execute_script("arguments[0].click();", button)
        except Exception as e:
            raise Exception(f"Login button not clickable: {e}")


    def is_still_on_login_page(self):
        return "login" in self.driver.current_url.lower()

    def are_username_password_visible(self):
        return(self.wait.until(EC.visibility_of_element_located(self.email_input)).is_displayed()
               and self.wait.until(EC.visibility_of_element_located(self.password_input)).is_displayed())

    def is_login_button_enabled(self):
        button = self.wait.until(EC.presence_of_element_located((self.LOGIN_BTN)))
        return button.is_enabled()

    def wait_for_dashboard(self):
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        self.handle_overlay_and_popup()
        self.wait.until(EC.element_to_be_clickable(self.profile_icon))

    def handle_overlay_and_popup(self):
       try:

           self.wait.until(EC.invisibility_of_element_located(self.overlay))
       except:
           pass

       try:
           popup_element = self.driver.find_element(*self.popup)
           self.driver.execute_script("arguments[0].style.display='none';", popup_element)
       except:
           pass

    def logout(self):
        profile = self.wait.until(EC.element_to_be_clickable(self.profile_icon))
        self.driver.execute_script("arguments[0].click();", profile)

        logout = self.wait.until(EC.element_to_be_clickable(self.logoutBtn))
        self.driver.execute_script("arguments[0].click();", logout)
