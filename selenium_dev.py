from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import os, time

# ---------- helper: datalist ----------
def set_datalist_value(driver, input_webelement, value):
    """
    Fija el valor de un <input list="..."> validando que exista en <datalist>.
    Dispara eventos 'input' y 'change' como si lo escribiera el usuario.
    """
    list_id = input_webelement.get_attribute("list")
    assert list_id, "El input no tiene atributo 'list'"

    options = driver.find_elements(By.CSS_SELECTOR, f"#{list_id} option")
    values = [o.get_attribute("value") for o in options]
    assert value in values, f"'{value}' no existe en el datalist: {values}"

    driver.execute_script("""
      const el = arguments[0], val = arguments[1];
      el.value = val;
      el.dispatchEvent(new Event('input', {bubbles:true}));
      el.dispatchEvent(new Event('change', {bubbles:true}));
    """, input_webelement, value)

# ---------- driver ----------
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    driver.maximize_window()

    wait.until(EC.visibility_of_element_located((By.NAME, "my-text")))

    # Campos de texto
    driver.find_element(By.NAME, "my-text").send_keys("Texto de prueba mauro")
    driver.find_element(By.NAME, "my-password").send_keys("12345678")
    driver.find_element(By.NAME, "my-textarea").send_keys("Texto de prueba MAURO")

    select = Select(driver.find_element(By.NAME, "my-select"))
    select.select_by_visible_text("One")  
    datalist_input = wait.until(EC.visibility_of_element_located((By.NAME, "my-datalist")))
    set_datalist_value(driver, datalist_input, "San Francisco") 

    driver.find_element(By.NAME, "my-file").send_keys("/Users/pardomauricio/Desktop/11.png")

    chk1 = driver.find_element(By.ID, "my-check-1")
    if chk1.is_selected():
        chk1.click()
    chk2 = driver.find_element(By.ID, "my-check-2")
    if not chk2.is_selected():
        chk2.click()

    driver.find_element(By.ID, "my-radio-2").click()

    
    color = driver.find_element(By.NAME, "my-colors")
    driver.execute_script("""
        const el = arguments[0];
        el.value = arguments[1];
        el.dispatchEvent(new Event('input', {bubbles:true}));
        el.dispatchEvent(new Event('change', {bubbles:true}));
    """, color, "#563d0c")

    date_input = driver.find_element(By.NAME, "my-date")
    date_input.clear()
    date_input.send_keys("08/07/2025")
    date_input.send_keys(Keys.ENTER)
    range_input = driver.find_element(By.NAME, "my-range")


    driver.execute_script("""
        const el = arguments[0];
        el.value = 10;  // valor máximo permitido en el demo
        el.dispatchEvent(new Event('input', {bubbles:true}));
        el.dispatchEvent(new Event('change', {bubbles:true}));
    """, range_input)

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Verifica la página de resultado
    wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h1")))
    print("Formulario enviado con todos los controles configurados correctamente.")

finally:
    time.sleep(2)
    driver.quit()