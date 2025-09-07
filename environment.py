from selenium import webdriver


def before_scenario(context, scenario):
    context.driver = webdriver.Chrome()
    return context

def after_scenario(context, scenario):
    context.driver.quit()