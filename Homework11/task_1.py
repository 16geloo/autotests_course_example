# Перейти на https://sbis.ru/
# Перейти в раздел "Контакты"
# Найти баннер Тензор, кликнуть по нему
# Перейти на https://tensor.ru/
# Проверить, что есть блок новости "Сила в людях"
# Перейдите в этом блоке в "Подробнее" и убедитесь, что открывается https://tensor.ru/about
# Для сдачи задания пришлите код и запись с экрана прохождения теста


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

browser = webdriver.Chrome()
browser.maximize_window()
wait = WebDriverWait(browser, 10)
sbis_site = 'https://sbis.ru/'

try:
    print('Открываем https://sbis.ru/')
    browser.get(sbis_site)

    print('Переходим в раздел "Контакты"')
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.sbisru-Header__menu-item [href="/contacts"]'))).click()

    print('Клик по баннеру Тензор')
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.sbisru-Contacts__logo-tensor'))).click()

    print('Переходим на вкладку tensor.ru')
    wait.until(EC.number_of_windows_to_be(2))
    browser.switch_to.window(browser.window_handles[1])

    print('Проверяем блок "Сила в людях"')
    wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, '.tensor_ru-Index__block4'), 'Сила в людях'))
    block = browser.find_element(By.CSS_SELECTOR, '.tensor_ru-Index__block4')
    assert block.is_displayed(), 'Блок "Сила в людях" не отображается'
    assert 'Сила в людях' in block.text, 'На странице нет блока "Сила в людях"'

    print('Переходим по ссылке "Подробнее"')
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.tensor_ru-Index__block4 a[href="/about"]'))).click()

    print('Проверяем адрес страницы "О компании"')
    wait.until(EC.url_contains('/about'))
    assert browser.current_url == 'https://tensor.ru/about', 'Открылась не страница "О компании"'
finally:
    browser.quit()
