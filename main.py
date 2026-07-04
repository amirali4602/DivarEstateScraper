from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import openpyxl
from datetime import datetime
# from tqdm import tqdm
T = ".kt-title-row__title"
#agency
C1="#app > div:nth-child(1) > div > div.real-estate__header > div.kt-page-title > div.kt-page-title__texts > h1"
C1="#app > div.real-estate.kt-container > div.real-estate__header > div.kt-page-title > div.kt-page-title__texts > h1"
#active posts
C2=""
#agents
C3=""
Button = "div.kt-tab:nth-child(2) > p:nth-child(1)"


Book_data = openpyxl.load_workbook("Data.xlsx")
Book_info = openpyxl.load_workbook("info.xlsx")
info = Book_info.active
data = Book_data.active
rows = data.max_row
f1=data.cell(1,6).value
# Create a new instance of the Chrome driver
now = datetime.now()
driver = webdriver.Chrome()
for i in range(rows):
    # Navigate to the website
    j = i+1
    v=data.cell(j,1).value
    driver.get(f1+v)

    try:
        login_modal = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, Button))
                )
        
    #print the text of the modal
    finally:
        b=driver.find_element(By.CSS_SELECTOR, Button)
        b.click()

    try:
        login_modal = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".kt-col-12"))
                )
        
    #print the text of the modal
    finally:
        numlist=len(driver.find_elements(By.CSS_SELECTOR,".kt-col-12"))
        C2=f"div.kt-col-12:nth-child({numlist-1}) > div:nth-child(1) > div:nth-child(2) > p:nth-child(1)"
        C3=f"div.kt-col-12:nth-child({numlist}) > div:nth-child(1) > div:nth-child(2) > p:nth-child(1)"

        agency = driver.find_element(By.CSS_SELECTOR,C1).text
        agents = driver.find_element(By.CSS_SELECTOR,C3).text
        posts = driver.find_element(By.CSS_SELECTOR,C2).text

        info.cell(j+1,1).value = agency
        info.cell(j+1,2).value = agents
        info.cell(j+1,3).value = posts
        info.cell(j+1,4).value = f1+v
        Book_info.save(f"Data/{now.strftime("%Y-%m-%d")}.xlsx")


Book_info.save(f"Data/{now.strftime("%Y-%m-%d")}.xlsx")
