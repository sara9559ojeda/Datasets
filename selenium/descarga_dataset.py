from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import shutil

webdriver_path =  r"C:\chromedriver-win64\chromedriver.exe"

download_dir = os.path.join(os.getcwd(), "datasets")
if not os.path.exists(download_dir):
    os.makedirs(download_dir)

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)  
prefs = {
    "download.default_directory": download_dir, 
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
}
chrome_options.add_experimental_option("prefs", prefs)

service = Service(webdriver_path)
driver = webdriver.Chrome(service=service, options=chrome_options)

try:
    driver.get("https://www.datos.gov.co/")

    descubre_tile = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//div[@class='dataset-fact-tile' and .//p[text()='DESCUBRE']]"))
    )
    descubre_tile.click()

    dataset_link = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Inventario de activos de información de la Subred Sur Occidente 2025')]"))
    )
    dataset_link.click()

    driver.switch_to.window(driver.window_handles[-1])

    download_button = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, '.xlsx') and contains(@class,'download-file-link')]"))
    )
    download_button.click()

    time.sleep(10)

    for file in os.listdir(download_dir):
        if file.endswith(".xlsx"):
            old_path = os.path.join(download_dir, file)
            new_path = os.path.join(download_dir, "inventario.xlsx")
            shutil.move(old_path, new_path)
            print(f" Archivo descargado y renombrado en: {new_path}")
            break

except Exception as e:
    print(" Error:", e)

finally:
    driver.quit()
