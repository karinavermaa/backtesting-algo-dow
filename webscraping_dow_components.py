import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup

def scrape_djia_tables(url="https://en.wikipedia.org/wiki/Historical_components_of_the_Dow_Jones_Industrial_Average"):
    chrome_options = Options()
    chrome_options.add_argument("--headless")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    driver.get(url)
    driver.implicitly_wait(5)

    soup = BeautifulSoup(driver.page_source, "html.parser")
    driver.quit()

    dfs = {}
    for i, table in enumerate(soup.select("table.wikitable")):
        heading = None
        for prev in table.find_all_previous():
            if prev.name in ["h2", "h3", "h4", "p"]:
                heading = prev.get_text(strip=True)
                break
        df = pd.read_html(str(table))[0]
        dfs[i] = {"heading": heading, "data": df}

    return dfs




