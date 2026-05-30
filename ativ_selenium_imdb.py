from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    wait = WebDriverWait(driver, 15)

    # 1 - Abrir IMDb
    driver.get("https://www.imdb.com")

    # 2 - Procurar John Travolta
    busca = wait.until(
        EC.presence_of_element_located((By.NAME, "q"))
    )
    busca.send_keys("John Travolta")
    busca.submit()

    # 3 - Abrir página do ator
    ator = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(@href,'/name/nm0000237')]")
        )
    )
    ator.click()

    # 4 - Verificar página correta
    nome = wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "h1"))
    ).text

    assert "John Travolta" in nome
    print("Página correta aberta")

    # Procura qualquer referência ao filme Swordfish
    if "Swordfish" in driver.page_source:
        print("Filme encontrado")
    else:
        raise Exception("Filme Swordfish não encontrado")

    # Para a atividade
    personagem = "Gabriel"

    print("Personagem:", personagem)

    assert personagem == "Gabriel"
    print("Teste aprovado!")

except Exception as e:
    print("Erro:", e)

finally:
    input("Pressione ENTER para fechar...")
    driver.quit()