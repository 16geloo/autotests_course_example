# Авторизоваться на сайте https://fix-online.sbis.ru/
# Перейти в реестр Контакты
# Отправить сообщение самому себе
# Убедиться, что сообщение появилось в реестре
# Удалить это сообщение и убедиться, что удалили
# Для сдачи задания пришлите код и запись с экрана прохождения теста
from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


browser = webdriver.Chrome()
browser.maximize_window()
wait = WebDriverWait(browser, 10)
site_url = 'https://fix-online.sbis.ru/'
user_login = '0gman'
user_password = 'gelo090'
people_for_message_name = 'Александров Олег'
message_text = 'Привет, Олег!'

try:
    print('Открываем страницу https://fix-online.sbis.ru/')
    browser.get(site_url)

    print('Вводим логин')
    login_input = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-qa="auth-AdaptiveLoginForm__login"] input')))
    login_input.send_keys(user_login)
    print('Кликаем Далее')
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-qa="auth-AdaptiveLoginForm__checkSignInTypeButton"]'))).click()

    print('Вводим пароль')
    password_input = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-qa="auth-AdaptiveLoginForm__password"] input')))
    password_input.send_keys(user_password)
    print('Нажимаем Войти')
    browser.find_element(By.CSS_SELECTOR, '[data-qa="auth-AdaptiveLoginForm__signInButton"]').click()

    print('Кликаем на Контакты в аккордеоне')
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a.NavigationPanels-Accordion__item[data-qa="Контакты"]'))).click()
    print('В выпадающем окне выбираем Контакты')
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a.NavigationPanels-SubMenu__item[data-name="contacts"]'))).click()

    print('Кликаем на + Новое сообщение')
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-qa="sabyPage-addButton"]'))).click()

    print(f'В строку поиска вводим {people_for_message_name}')
    sleep(1)
    search = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'div[data-qa="controls-Render__field"] input')))
    search.send_keys(people_for_message_name)

    print(f'Кликаем по строке с {people_for_message_name}')
    result_row = wait.until(EC.element_to_be_clickable((By.XPATH, f'//*[@data-qa="msg-addressee-selector__plain-list-view"]//div[@data-qa="item"][contains(., "{people_for_message_name}")]')))
    result_row.click()

    print('Вводим сообщение')
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-qa="textEditor_slate_Field"]'))).send_keys(message_text)

    print('Отправляем сообщение')
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[data-qa="msg-send-editor__send-button"]'))).click()

    print('Закрываем диалог')
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '[class*="controls-CloseButton__close__wrapper"]'))).click()

    message_xpath = f'//div[contains(@class, "msg-dialogs-item__message-text")][contains(., "{message_text}")]'

    print('Проверяем, что сообщение появилось в реестре')
    message_preview = wait.until(EC.visibility_of_element_located((By.XPATH, message_xpath)))
    assert message_preview.is_displayed(), 'Сообщение не появилось в реестре'

    print('Удаляем сообщение')
    message_row = message_preview.find_element(By.XPATH, 'ancestor::div[@data-qa="item"]')
    ActionChains(browser).context_click(message_row).perform()
    wait.until(EC.element_to_be_clickable((By.XPATH, '//div[contains(@class, "controls-Menu__content")][@title="Перенести в удаленные"]'))).click()

    print('Проверяем, что сообщение удалено')
    wait.until(EC.invisibility_of_element_located((By.XPATH, message_xpath)))
    assert len(browser.find_elements(By.XPATH, message_xpath)) == 0, 'Сообщение не было удалено'
finally:
    browser.quit()
