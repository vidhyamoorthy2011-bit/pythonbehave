import allure
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.common.exceptions import WebDriverException


def before_all(context):
    context.driver = webdriver.Chrome()


def before_scenario(context, scenario):
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()


def after_step(context, step):
    if step.status == 'failed':
        try:
            allure.attach(context.driver.get_screenshot_as_png(),name = f"Failed Step - {step.name}",
                          attachment_type=AttachmentType.PNG)
        except:
            pass

def after_scenario(context, scenario):
    try:
        allure.attach(context.driver.get_screenshot_as_png,name = f"Scenario End - {scenario.name}",
                      attachment_type=AttachmentType.PNG)
    except:
        pass
    context.driver.quit()

def after_all(context):
    pass




