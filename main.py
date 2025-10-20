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

# TODO: implementar essa função onde o pop up do google e a rejeição dos cookies podem aparecer.
def reject_all_cookies():
    time.sleep(5)
    driver.find_element(By.CSS_SELECTOR, '#google-Only-Modal > div > div.google-Only-Modal-Upper-Row > button').click()
    #wait here
    time.sleep(5)
    driver.find_element(By.CSS_SELECTOR, '#onetrust-reject-all-handler').click()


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

proceed = True
count = 2

while proceed:
    for job in range(2, 21):

        try:
            jobs = driver.find_element(By.XPATH, f'/html/body/main/div/div[2]/div/div[5]/div/div[1]/div[5]/div/ul/li[{job}]/div/div/div/div[1]/div/div/table/tbody/tr/td/div[1]/h2/a/span')
            print(jobs.text)
            driver.execute_script("window.scrollBy(0, 500);") 
            if "fortaleça seu perfil" in driver.page_source.lower():
                driver.find_element(By.CSS_SELECTOR, "#uip-micro-content-provider > div > div > div.css-12damdt.esu7hk30 > div.css-vlpel9.e1gufzzf0 > div.css-z6gepg.eu4oa1w0 > div.css-u74ql7.eu4oa1w0 > button").click()
                driver.find_element(By.CLASS_NAME, "css-1nbp994").click()

        except:
            pass

    while True:
        question = input("Would you like to proceed? (y) or (n)").lower()
        if question == 'y':
            try:
                driver.find_element(By.XPATH, f'/html/body/main/div/div[2]/div/div[5]/div/div[1]/nav/ul/li[{count}]/a').click()
                count = 4
                break
            except:
                print("final alcançado.")
        elif question == 'n':
            proceed = False
            driver.quit()
            break
        else:
            print("Character not recognised.\n")


# Daqui para baixo é para acessar sua conta do indeed.

# # wait here
# time.sleep(2)
# driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/div/main/div/div/div[2]/div/div[2]/div[1]/button').click()

# # wait here
# time.sleep(2)
# driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/div/main/div/div/div[2]/div/div[2]/div[1]/button').click()

# #wait here
# time.sleep(3)
# driver.switch_to.window(driver.window_handles[1])

# time.sleep(5)
# sla = driver.find_element(By.TAG_NAME, 'input')

## email vai aqui
# sla.send_keys("")

# driver.find_element(By.XPATH, '/html/body/div[2]/div[1]/div[2]/c-wiz/main/div[3]/div/div[1]/div/div/button')