from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

# Упражнение 3. Поле ввода (альтернативная версия с Chrome)
# В оригинальном задании требуется Firefox
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Открыть браузер и перейти на страницу
    driver.get("http://the-internet.herokuapp.com/inputs")

    # Дать странице время для загрузки
    time.sleep(2)

    # Найти поле ввода
    input_field = driver.find_element(By.TAG_NAME, "input")

    # Ввести в поле текст Sky
    input_field.send_keys("Sky")

    # Дать время, чтобы увидеть результат
    time.sleep(2)

    # Очистить это поле
    input_field.clear()

    # Дать время, чтобы увидеть результат
    time.sleep(2)

    # Ввести в поле текст Pro
    input_field.send_keys("Pro")

    # Дать время, чтобы увидеть результат
    time.sleep(2)

    print("Упражнение 3 выполнено успешно!")

except Exception as e:
    print(f"Произошла ошибка: {e}")

finally:
    # Закрыть браузер (метод quit())
    driver.quit()
