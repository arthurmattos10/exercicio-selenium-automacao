import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

print("Iniciando a Aula Prática de Selenium... preparando ambiente\n")

caminho_arquivo = f"file://{Path(__file__).parent.absolute()}/playground.html"
driver = webdriver.Chrome() 
driver.get(caminho_arquivo) 
driver.maximize_window() 

acoes_avancadas = ActionChains(driver) 
time.sleep(2)

try:
    print("Executando clique simples...")
    caixa_clique = driver.find_element(By.ID, 'caixa-clique') 
    caixa_clique.click() 
    time.sleep(2)

    print("Executando duplo clique...")
    caixa_duplo = driver.find_element(By.ID, 'caixa-duplo')
    acoes_avancadas.double_click(caixa_duplo).perform() 
    time.sleep(2)

    print("Executando clique com o botão direito...")
    caixa_direito = driver.find_element(By.ID, 'caixa-direito')
    acoes_avancadas.context_click(caixa_direito).perform()
    time.sleep(2)

    print("Limpando texto e digitando com o teclado...")
    area_teclado = driver.find_element(By.ID, 'area-teclado')
    area_teclado.click() 

    acoes_avancadas\
        .key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL)\
        .send_keys(Keys.BACKSPACE)\
        .perform() 

    time.sleep(1)

    area_teclado.send_keys("Automação concluída com sucesso!")
    time.sleep(3)

    print("\n✅ Todas as ações foram executadas com sucesso.")

finally:
    print("Encerrando o navegador...")
    driver.quit()