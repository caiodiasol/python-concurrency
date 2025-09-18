from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Configurar Chrome em modo headless (sem abrir janela)
chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")

driver = webdriver.Chrome(options=chrome_options)

url = "https://www.imdb.com/pt/"
driver.get(url)

try:
    # Esperar até que a tabela esteja presente (até 10 segundos)
    table = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'table[data-caller-name="chart-moviemeter"]'))
    )
    tbody = table.find_element(By.TAG_NAME, 'tbody')
    
    rows = tbody.find_elements(By.TAG_NAME, 'tr')
    for row in rows:
        title = row.find_element(By.CLASS_NAME, 'titleColumn').text
        print(title)

except Exception as e:
    print("Erro ao localizar tabela:", e)

finally:
    driver.quit()
