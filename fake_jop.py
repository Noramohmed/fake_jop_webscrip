from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

options = Options()
options.add_argument("start-maximized")

driver = webdriver.Chrome(options=options)
driver.get("https://realpython.github.io/fake-jobs/")

wait = WebDriverWait(driver, 10)

# نجيب كل الوظائف
jobs = wait.until(EC.presence_of_all_elements_located(
    (By.XPATH, "//div[@class='card-content']")
))

results = []

for job in jobs:
    driver.execute_script("arguments[0].scrollIntoView();", job)
    time.sleep(0.2)

    try:
        title = job.find_element(By.XPATH, ".//h2[@class='title is-5']").text
    except:
        title = None

    try:
        company = job.find_element(By.XPATH, ".//h3[@class='subtitle is-6 company']").text
    except:
        company = None

    try:
        location = job.find_element(By.XPATH, ".//p[@class='location']").text
    except:
        location = None

    results.append((title, company, location))

# طباعة النتائج
for title, company, location in results:
    print(f"{title} - {company} - {location}")

driver.quit()