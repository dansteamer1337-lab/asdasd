from selenium import webdriver
from selenium.webdriver import Remote
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# URL хаба (сервера, который мы запустили через Docker)
GRID_URL = "http://localhost:4444"

def test_google_search():
    # Говорим тесту, чтобы он запускался на Удаленном Сервере (Grid), а не локально
    # Для Chrome
    options = Options()
    # Это строка подключения к нашему Docker-хабу
    driver = Remote(command_executor=GRID_URL, options=options)
    
    try:
        driver.get("https://www.google.com")
        assert "Google" in driver.title
        print(f"Test passed. Title: {driver.title}")
    finally:
        driver.quit()

def test_python_org():
    # Для Firefox
    from selenium.webdriver.firefox.options import Options as FirefoxOptions
    options = FirefoxOptions()
    driver = Remote(command_executor=GRID_URL, options=options)
    
    try:
        driver.get("https://www.python.org")
        assert "Python" in driver.title
        print(f"Test passed. Title: {driver.title}")
    finally:
        driver.quit()