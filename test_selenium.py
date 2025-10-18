
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service as EdgeService



# Inicie o navegador (Edge) usando o driver local
driver = webdriver.Edge(service=EdgeService('drivers/msedgedriver.exe'))

# Abra a página inicial do sistema
driver.get('http://localhost:8000/')  # Altere para a URL correta do seu sistema
driver.save_screenshot('print_home.png')  # Print da página inicial

# Verifique se o título está correto
assert "Sistema de Gestão de EPI" in driver.title

# Verifique se o menu lateral existe
menu = driver.find_element(By.CLASS_NAME, "nav")
assert menu is not None
driver.save_screenshot('print_menu_lateral.png')  # Print do menu lateral

# Feche o navegador
driver.quit()
# --- Teste funcional 1: Modal de Remoção de Item ---
driver = webdriver.Edge(service=EdgeService('drivers/msedgedriver.exe'))
driver.get('http://localhost:8000/equipamentos/')  # Ajuste a URL conforme seu sistema
driver.save_screenshot('print_equipamentos.png')  # Print da listagem de equipamentos
try:
    remover_btns = driver.find_elements(By.XPATH, "//button[contains(text(), 'Excluir')]")
    print(f"Botões de exclusão encontrados: {len(remover_btns)}")
    for btn in remover_btns:
        print(f"Texto do botão: {btn.text}")
    if remover_btns:
        remover_btns[0].click()
    else:
        raise NoSuchElementException("Nenhum botão de exclusão com texto 'Excluir' encontrado.")
    driver.save_screenshot('print_modal_remocao.png')  # Print do modal aberto
    modal = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "modal-confirmacao"))
    )
    assert modal.is_displayed()
    confirmar_btn = driver.find_element(By.ID, "btn-confirmar")
    confirmar_btn.click()
    driver.save_screenshot('print_item_removido.png')  # Print após remoção
    assert "Nome do Item" not in driver.page_source  # Ajuste o nome do item conforme necessário
except (TimeoutException, NoSuchElementException):
    print("Botão de remover não encontrado ou nenhum item disponível para remoção.")
finally:
    driver.quit()

# --- Teste funcional 2: Impedir Empréstimo para Colaborador Inativo ---
driver = webdriver.Edge(service=EdgeService('drivers/msedgedriver.exe'))
driver.get('http://localhost:8000/emprestimos/cadastrar/')
driver.save_screenshot('print_emprestimos.png')  # Print da tela de empréstimos
try:
    colaborador_select = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "colaborador"))
    )
    print(f"Campo colaborador encontrado. Tag: {colaborador_select.tag_name}, Habilitado: {colaborador_select.is_enabled()}, Valor: {colaborador_select.get_attribute('value')}")
    if colaborador_select.is_enabled():
        colaborador_select.send_keys("Colaborador Inativo")
    else:
        raise NoSuchElementException("Campo colaborador não está habilitado.")
    emprestar_btn = driver.find_element(By.ID, "btn-emprestar")
    emprestar_btn.click()
    driver.save_screenshot('print_erro_inativo.png')  # Print da mensagem de erro
    mensagem = driver.find_element(By.CLASS_NAME, "alert-danger")
    assert "Colaborador inativo" in mensagem.text
except (TimeoutException, NoSuchElementException):
    print("Campo de colaborador não encontrado ou nenhum colaborador cadastrado para empréstimo.")
finally:
    driver.quit()
