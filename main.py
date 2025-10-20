from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webelement import WebElement
from seleniumbase import SB
import time


driver = webdriver.Chrome()


def delete_all_from_input(element: WebElement):
    element.send_keys(Keys.CONTROL, 'a')
    element.send_keys(Keys.BACKSPACE)


POSITION_LOCATION = ('Desenvolvedor Web', 'São Paulo')


driver.get("https://br.indeed.com/")
time.sleep(3)


if "captcha" in driver.page_source.lower():
    print("Captcha detectado! Resolvendo Captcha...")

    with SB(uc=True) as sb:
        sb.activate_cdp_mode(driver.current_url)
        sb.sleep(3)
        sb.uc_gui_click_captcha()
        sb.sleep(5)

        cookies = sb.get_cookies()
        driver.delete_all_cookies()
        for cookie in cookies:
            driver.add_cookie(cookie)

    print("Captcha resolvido!...")
    driver.refresh()
    time.sleep(5)


sb.sleep(10)
input_elements = driver.find_elements(By.TAG_NAME, 'input')

cont = 0
for element in input_elements:
    if cont == 0:
        try:
            # wait here
            time.sleep(5)
            driver.find_element(By.CSS_SELECTOR, '#google-Only-Modal > div > div.google-Only-Modal-Upper-Row > button').click()
            #wait here
            time.sleep(5)
            driver.find_element(By.CSS_SELECTOR, '#onetrust-reject-all-handler').click()
        except:
            print("Deu erro aqui")

    element.click()
    delete_all_from_input(element)
    element.send_keys(POSITION_LOCATION[cont])
    cont += 1
    
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

# wait here
time.sleep(5)

jobs = driver.find_elements(By.CSS_SELECTOR, '#mosaic-provider-jobcards > ul')

sla = jobs.get_attribute("innerHTML")

print(sla)

#TODO: Usar o xPath parcial ou o CSS Selector para pegar todos as informações da div.
primeiro_css = "#mosaic-provider-jobcards > ul > li:nth-child(2) > div > div > div > div.slider_item.css-17bghu4.eu4oa1w0 > div > div > table > tbody > tr > td"

primeiro_xpath = '//*[@id="mosaic-provider-jobcards"]/ul/li[2]/div/div/div/div[1]/div/div/table/tbody/tr/td'

segundo_css = '#mosaic-provider-jobcards > ul > li:nth-child(3) > div > div > div > div.slider_item.css-17bghu4.eu4oa1w0 > div > div > table > tbody > tr > td'

segundo_xpath = '//*[@id="mosaic-provider-jobcards"]/ul/li[3]/div/div/div/div[1]/div/div/table/tbody/tr/td'