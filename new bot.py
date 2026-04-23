from pprint import pprint
import time
from pprint import pprint

import requests
import json



BOT_TOKEN = "8046632811:AAHSJlsiLy-YJOWbDzPA57r50Plegy4_HBg"
chat_id = 1805661160
name = "Олег"
offset = -2
cat = "https://api.thecatapi.com/v1/images/search"
while True:
    api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates?offset={offset+1}?timeout=60"

    updates = requests.get(api_url).json()
    pprint(updates)

    if updates["result"]:
        for update in updates["result"]:
            cat_new = requests.get(cat).json()
            cat_photo = cat_new[0]['url']
            pprint(update["message"]["chat"]["id"])
            api_url_send_mess = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto?chat_id={update['message']['chat']['id']}&photo={cat_photo}"
            requests.get(api_url_send_mess)
            offset = update['update_id']

    time.sleep(1)


