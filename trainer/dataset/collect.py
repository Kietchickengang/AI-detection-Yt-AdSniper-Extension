import os
import sys
import time
import random
from pathlib import Path

from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from config.config import (
    default_sample_amount,
    max_wait_time,
    sleep_time,
    skip_btn_pattern,
    train_custom_option,
    train_menu_setting,
)

load_dotenv()
video_list = []
for idx in range(3):
    video_list.append(os.getenv(f"SAMPLE_YT_VID{idx}"))

options = webdriver.ChromeOptions()
for opt in train_menu_setting:
    options.add_argument(f"--{opt}")
driver = webdriver.Chrome(options=options)

custom_option = train_custom_option

def collect_data(amount=default_sample_amount):
    collected = 0
    print("------- BEGIN -------")
    while collected < amount:
        choose_vid = random.choice(video_list)
        print(f"[+] Playing video: {choose_vid}")
        driver.get(choose_vid)

        try:
            wait = WebDriverWait(driver, max_wait_time)
            wait.until(EC.presence_of_element_located((By.TAG_NAME, "video")))
            for co in custom_option:
                driver.execute_script(co)

            wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, skip_btn_pattern))
            )

            print("[!] Sample detected")
            time.sleep(sleep_time)

            save_file_name = f"train_data_sample_no{collected}.png"
            full_path = os.path.join("./samples", save_file_name)
            driver.save_screenshot(full_path)

            print("[*] Saved")
            collected += 1
        except Exception as err:
            print("[-] No found. Skip & try again")

    print("------- DONE -------")
    driver.quit()

collect_data(100)
