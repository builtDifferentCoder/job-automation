from selenium import webdriver

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
import time


chrome_driver=r"C:\chromedriver-win64\chromedriver.exe"

service=Service(chrome_driver)



driver=webdriver.Chrome(service=service)
wait=WebDriverWait(driver,10)

url="https://www.linkedin.com/jobs/search/?currentJobId=4317655990&f_WT=2&keywords=python%20developer&origin=JOB_SEARCH_PAGE_LOCATION_SUGGESTION&refresh=true"
driver.get(url)

sign_in_button=driver.find_element(By.LINK_TEXT,
                                   value="Sign in")
time.sleep(5)
driver.execute_script("arguments[0].click();", sign_in_button)
# sign_in_button.click()



email=driver.find_element(By.ID,value="username")
email.send_keys("u3258939982@gmail.com")

password=driver.find_element(By.ID,value="password")
password.send_keys("builtDifferentCoder@794.com")

password.send_keys(Keys.ENTER)

time.sleep(5)

all_listings=driver.find_elements(By.CSS_SELECTOR,
                                  value=".job-card-container--clickable")

for listing in all_listings:
    listing.click()
    time.sleep(5)
    try:
        apply_button=driver.find_element(By.ID,value="jobs-apply-button-id")
        apply_button.click()

        time.sleep(5)
        continue_button=driver.find_element(By.ID,value="jobs-apply-button-id")
        continue_button.click()

        time.sleep(5)
        phone_input=driver.find_element(By.ID,value="single-line-text-form-component-formElement-urn-li-jobs-applyformcommon-easyApplyFormElement-4317655990-9-phoneNumber-nationalNumber")
        if phone_input.text=="":
            phone_input.send_keys("03400421437")

        submit_button=driver.find_element(By.CSS_SELECTOR,value="footer button")
        if submit_button.get_attribute("data-control-name")=="continue_unify":
            close_button=driver.find_element(By.CLASS_NAME,value="artdeco-modal__dismiss")
            close_button.click()
            time.sleep(5)
            discard_button=driver.find_element(By.CLASS_NAME,
                                               value="artdeco-modal__confirm-dialog-btn")[1]
            discard_button.click()
            continue
        else:
            submit_button.click()

        time.sleep(5)
        close_button = driver.find_element(By.CLASS_NAME,
                                           value="artdeco-modal__dismiss")
        close_button.click()

    except NoSuchElementException as e:
        print(e)
        continue

input("Press Enter to continue...")


