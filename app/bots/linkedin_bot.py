import time
import pickle

import undetected_chromedriver as uc

from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
  
from selenium.webdriver.common.keys import Keys


from selenium.common.exceptions import *


class LinkedInBot:

    def __init__(self):

        options = uc.ChromeOptions()

        options.add_argument("--start-maximized")

        options.add_argument("--disable-blink-features=AutomationControlled")

        options.add_argument("--disable-notifications")

        options.add_argument("--disable-popup-blocking")

        options.add_argument("--disable-extensions")

        options.add_argument("--disable-dev-shm-usage")

        options.add_argument("--no-sandbox")

        self.driver = uc.Chrome(
            options=options,
            use_subprocess=True
        )

        self.driver.set_page_load_timeout(60)

    def login(self):

        driver = self.driver

        try:

            print("Trying cookie login...")

            driver.get("https://www.linkedin.com")

            time.sleep(5)

            cookies = pickle.load(
                open("linkedin_cookies.pkl", "rb")
            )

            for cookie in cookies:

                try:
                    driver.add_cookie(cookie)
                except:
                    pass

            driver.refresh()

            time.sleep(5)

            print("Logged in using cookies")

        except:

            print("Manual login required")

            driver.get("https://www.linkedin.com/login")

            input("Login manually in browser THEN press ENTER...")

            pickle.dump(
                driver.get_cookies(),
                open("linkedin_cookies.pkl", "wb")
            )

            print("Cookies saved successfully")

    def search_jobs(self, keyword):

        driver = self.driver

        url = f"https://www.linkedin.com/jobs/search/?keywords={keyword}"

        print(f"Searching jobs for: {keyword}")

        try:

            driver.get(url)

        except Exception as e:

            print("Timeout occurred")

            driver.execute_script("window.stop();")

        time.sleep(5)

        print("Jobs page opened")
        
    def get_jobs(self):

        driver = self.driver

        jobs_data = []

        time.sleep(5)

        jobs = driver.find_elements(
            By.CSS_SELECTOR,
            ".job-card-container"
        )

        print(f"Found jobs: {len(jobs)}")

        
        for index, job in enumerate(jobs):

            try:

                print(f"\nReading Job {index + 1}")

                print(job.text)

                job.click()

                time.sleep(5)

                easy_apply = False

                try:

                    driver.find_element(
                        By.XPATH,
                        "//button[contains(., 'Easy Apply')]"
                    )

                    easy_apply = True

                    print("Easy Apply Found")

                except:
                    print("No Easy Apply")

                description = self.get_job_description()

                lines = job.text.split("\n")

                title = ""
                company = ""

                if len(lines) >= 1:
                    title = lines[0]

                if len(lines) >= 2:
                    company = lines[1]

                jobs_data.append({
                    "title": title,
                    "company": company,
                    "description": description
                })

            except Exception as e:

                print("Job Read Error:", e)


        return jobs_data

    def get_job_description(self):

        driver = self.driver

        try:

            time.sleep(5)

            selectors = [

                ".jobs-description",

                ".jobs-box__html-content",

                ".jobs-description-content",

                ".jobs-description__content",

                ".job-details-jobs-unified-top-card__job-description",

                ".jobs-search__job-details--wrapper"
            ]

            for selector in selectors:

                try:

                    element = driver.find_element(
                        By.CSS_SELECTOR,
                        selector
                    )

                    text = element.text

                    if len(text) > 100:

                        print("Description Found")

                        return text

                except:
                    pass

            print("Description not found")

            return ""

        except Exception as e:

            print("Description Error:", e)

            return ""

    def apply_to_job(self):

        driver = self.driver
        wait = WebDriverWait(driver, 20)

        try:
            print("Applying Job...")

            # CLICK EASY APPLY
            easy_apply_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//button[contains(., 'Easy Apply')]")
                )
            )

            driver.execute_script(
                "arguments[0].scrollIntoView(true);",
                easy_apply_btn
            )

            time.sleep(2)

            driver.execute_script(
                "arguments[0].click();",
                easy_apply_btn
            )

            print("Easy Apply Clicked")

            time.sleep(4)

            # MULTI STEP FORM
            while True:

                time.sleep(2)

                # UPLOAD RESUME
                try:
                    upload = driver.find_element(
                        By.XPATH,
                        "//input[@type='file']"
                    )

                    upload.send_keys(
                        r"D:\Other Projects\ai_job_agent\resume.pdf"
                    )

                    print("Resume Uploaded")

                    time.sleep(3)

                except:
                    print("No Resume Upload Field")

                # NEXT BUTTON
                try:

                    next_btn = driver.find_element(
                        By.XPATH,
                        "//button[contains(@aria-label,'Continue to next step')]"
                    )

                    if next_btn.is_displayed():

                        driver.execute_script(
                            "arguments[0].click();",
                            next_btn
                        )

                        print("Next Clicked")

                        time.sleep(3)

                        continue

                except:
                    pass

                # REVIEW BUTTON
                try:

                    review_btn = driver.find_element(
                        By.XPATH,
                        "//button[contains(@aria-label,'Review your application')]"
                    )

                    if review_btn.is_displayed():

                        driver.execute_script(
                            "arguments[0].click();",
                            review_btn
                        )

                        print("Review Clicked")

                        time.sleep(3)

                        continue

                except:
                    pass

                # SUBMIT BUTTON
                try:

                    submit_btn = driver.find_element(
                        By.XPATH,
                        "//button[contains(@aria-label,'Submit application')]"
                    )

                    if submit_btn.is_displayed():

                        driver.execute_script(
                            "arguments[0].click();",
                            submit_btn
                        )

                        print("APPLICATION SUBMITTED")

                        time.sleep(5)

                        break

                except:
                    pass

                print("No more steps")
                break

        except Exception as e:
            print("Apply Error:", e)





