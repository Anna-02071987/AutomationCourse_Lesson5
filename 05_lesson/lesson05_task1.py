from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

# Упражнение 1. Клик по кнопке с CSS-классом
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Открыть браузер Google Chrome и перейти на страницу
    driver.get("http://uitestingplayground.com/classattr")

    # Дать странице время для загрузки
    time.sleep(2)

    # Найти синюю кнопку по XPath (она имеет класс 'btn-primary')
    blue_button = driver.find_element(
        By.XPATH, "//button[contains(@class, 'btn-primary')]"
    )

    # Кликнуть на синюю кнопку
    blue_button.click()

    # Дать время, чтобы увидеть результат
    time.sleep(3)

    print("Упражнение 1 выполнено успешно!")

except Exception as e:
    print(f"Произошла ошибка: {e}")

finally:
    # Закрыть браузер
    driver.quit()
