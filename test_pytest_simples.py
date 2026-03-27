import pytest
from pathlib import Path
from selenium import webdriver

@pytest.fixture
def navegador():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_verificar_titulo_do_playground(navegador):

    pasta_atual = Path(__file__).parent.absolute()
    caminho_html = f"file://{pasta_atual}/playground.html" 

    navegador.get(caminho_html)

    assert navegador.title == "Playground Selenium"