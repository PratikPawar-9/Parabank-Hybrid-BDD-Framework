from behave import *
from selenium import webdriver
from PageObjects.LoginPage import LoginPage
from utilities.readProperties import ReadConfig


@given('User is on Parabank Login Page')
def steps_impl(context):
    browser = ReadConfig.getApplicationURL()
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()
    context.driver.get(browser)


@when('User enter valid username and password')
def steps_impl(context):
    context.login_paga = LoginPage(context.driver)
    context.login_paga.setUserName(ReadConfig.getUsername())
    context.login_paga.setPassword(ReadConfig.getPassword())

@when('Clicks on Login button')
def steps_impl(context):
    context.login_paga.clickLogin()

@then('User should redirected to Login Page')
def steps_impl(context):
    act_title = context.driver.title
    if act_title == "ParaBank | Accounts Overview":
        assert True
        context.driver.close()
    else:
        context.driver.save_screenshot('.\\Screenshots\\screenshot.png')
        context.driver.close()
        assert False



