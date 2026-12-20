import time
from selenium.webdriver.common.by import By


def test_add_task(driver, app_url):
    driver.get(app_url)
    title = "Selenium task " + str(int(time.time()))
    driver.find_element(By.ID, "task-input").send_keys(title)
    driver.find_element(By.ID, "add-btn").click()
    time.sleep(2)
    titles = [e.text for e in driver.find_elements(By.CLASS_NAME, "task-title")]
    assert title in titles
