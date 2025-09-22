from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait 
from selenium.webdriver.support import expected_conditions

# : Docs -> https://selenium-python.readthedocs.io

import os,time

# options = webdriver.ChromeOptions()

root_dir = os.path.dirname(__file__)
script_dir = os.path.join(root_dir, "chromedriver.exe")

# Driver init 

urls = {"Book_store": "https://books.toscrape.com/" , "Ecom_site": "https://scrapepark.org/", "google" : "https://google.com"} 
driver = None

try:
    service = Service(executable_path=script_dir)
    driver = webdriver.Chrome(service=service)
    print("Driver Initiated", driver)
except Exception as e:
    print("unable to initiate driver!")



if driver is not None:
    try:
        driver.get(urls["Book_store"])
    except Exception as e:
        print("Site not responding" , urls["Book_store"])

    try:
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable((By.LINK_TEXT , "Philosophy")))
        book_catagory = driver.find_element(By.LINK_TEXT , "Philosophy")
        print(book_catagory.text)
        book_catagory.click()

    except Exception as e:
        print("Element not found!")

    try:
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "sophies-world_966")))
        book_link = driver.find_element(By.PARTIAL_LINK_TEXT, "sophies-world_966")
        book_link.click()
        print(book_link.text)

    except Exception as e:
        print("Element not found")

    try:
        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".product_main p.price_color")))
        price = driver.find_element(By.CSS_SELECTOR, ".product_main p.price_color")
        print(price.text)

    except Exception as e:
        print("Element not found")

    driver.quit()