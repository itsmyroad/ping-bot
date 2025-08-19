import requests
import time

URL = 'https://script.google.com/macros/s/AKfycbynfEVxgYHd4sVlduXMomN4ugDfnXylmDD2ppHg4Oi1uiJbJ4AEMvQzClYQ1W2SBaC1Rw/exec'

while True:
    try:
        response = requests.get(URL)
        print("Відповідь скрипта:", response.text)
    except Exception as e:
        print("Помилка:", e)
    time.sleep(15)
