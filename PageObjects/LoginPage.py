from selenium.webdriver.common.by import By

class LoginPage:
    #locations :
    txtbox_username_xpath = "//input[@name='username']"
    txtbox_password_xpath = "//input[@name='password']"
    btn_login_xpath = "//input[@value='Log In']"
    btn_logout_xpath = "//a[text()='Log Out']"

    def __init__(self, driver):
        self.driver = driver

    def setUserName(self,username):
        self.driver.find_element(By.XPATH, self.txtbox_username_xpath).clear()
        self.driver.find_element(By.XPATH, self.txtbox_username_xpath).send_keys(username)

    def setPassword(self,password):
        self.driver.find_element(By.XPATH, self.txtbox_password_xpath).clear()
        self.driver.find_element(By.XPATH, self.txtbox_password_xpath).send_keys(password)

    def clickLogin(self):
        self.driver.find_element(By.XPATH, self.btn_login_xpath).click()

    def clickLogout(self):
        self.driver.find_element(By.XPATH, self.btn_logout_xpath).click()

