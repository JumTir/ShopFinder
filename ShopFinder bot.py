import os

import folium
import requests
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup, \
    FSInputFile, CallbackQuery
from aiogram.client.session.aiohttp import AiohttpSession

# proxy_url = "mtproto://ee477ccce74a28c13a2ef6ec9e01510c3164726976652e676f6f676c652e636f6d@win.sosproxy.space:443"
# session = AiohttpSession(proxy=proxy_url)



bot = Bot(token="8267077395:AAHTfbLLA0uonZWPvJ1nIcRHsKiEkqIsg0Q")
dp = Dispatcher()
all_media_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'all_media')
shops = []
lat_lon = []
shop_coordinate = []
shop_coordinate2 = []
shop_coordinate3 = []
shop_coordinate4 = []
shop_coordinate5 = []
shop_coordinate6 = []
shop_coordinate7 = []

keyboard = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="Отправить местоположение", request_location=True)]],
                               resize_keyboard=True)


@dp.message(Command(commands=['start']))
async def process_start_command(message: Message):
    await message.answer('Привет!\n Я бот-помошник, я могу помочь тебе найти магазин для повседневных покупок.\n Ты '
                         'можешь найти магазин! Для начала работы, дай доступ к геопозиции', reply_markup=keyboard)


@dp.message(F.location)
async def location_work(message: Message):
    await message.answer("Получил твоё местоположение, ищу ближайшие магазины.")
    await message.answer('Внимание!\nВ случае слишком долгого ожидания, отправьте геопозицию ещё раз.')
    print(message.location)

    def find_shops():
        lat = message.location.latitude
        lon = message.location.longitude
        radius = 500

        query = f"""
        [out:json];
        node
          ["shop"]
          (around:{radius},{lat},{lon});
        out;
        """

        url = 'https://overpass-api.de/api/interpreter'
        response = requests.post(url, data={'data': query})
        response.raise_for_status()
        data = response.json()

        shops = []
        for elem in data.get('elements', []):
            shop_info = {
                'name': elem.get('tags', {}).get('name', 'Без имени'),
                'type': elem.get('tags', {}).get('shop', 'Неизвестно'),
                'lat': elem.get('lat'),
                'lon': elem.get('lon')
            }
            shops.append(shop_info)
        return shops

    shopper = []
    shops = find_shops()
    if not shops:
        await message.answer("Магазины не найдены.")
    for shop in shops:
        if shop['type'] == 'supermarket':
            print(f"{shop['name']} ({shop['type']}): {shop['lat']}, {shop['lon']}")
            shopper.append(shop)
    print(shops)
    shops_supermarket = []
    for i in shops:
        if i['type'] == 'supermarket':
            if i['name'] == 'Ярче!':
                shop_coordinate.append(i['lat'])
                shop_coordinate.append(i['lon'])
                shop_coordinate.append(i['name'])
            if i['name'] == 'Пятёрочка':
                shop_coordinate2.append(i['lat'])
                shop_coordinate2.append(i['lon'])
                shop_coordinate2.append(i['name'])
            if i['name'] == 'Магнит':
                shop_coordinate3.append(i['lat'])
                shop_coordinate3.append(i['lon'])
                shop_coordinate3.append(i['name'])
            if i['name'] == 'Перекрёсток' or i['name'] == 'Перекресток':
                shop_coordinate4.append(i['lat'])
                shop_coordinate4.append(i['lon'])
                shop_coordinate4.append(i['name'])
            if i['name'] == 'Дикси':
                shop_coordinate5.append(i['lat'])
                shop_coordinate5.append(i['lon'])
                shop_coordinate5.append(i['name'])
            if i['name'] == 'ВкусВилл':
                shop_coordinate6.append(i['lat'])
                shop_coordinate6.append(i['lon'])
                shop_coordinate6.append(i['name'])
            button = InlineKeyboardButton(text=i['name'], callback_data=i['name'])
            button1 = [button]
            if len(button1) == 0:
                await message.answer('Магазины не найдены\nВозможно вас переместило в шереметьево, попробуйте отправить локацию вручную')
            shops_supermarket.append(button1)

    buttons_shops = InlineKeyboardMarkup(inline_keyboard=shops_supermarket)
    await message.answer('Нашёл магазины, выберите нужный', reply_markup=buttons_shops)
    lat_lon.append(message.location.latitude)
    lat_lon.append(message.location.longitude)


@dp.callback_query(F.data == 'Ярче!')
async def shop_work_yarche(callback: CallbackQuery):
    latitude = lat_lon[0]
    longitude = lat_lon[1]
    latitude_shop = shop_coordinate[0]
    longitude_shop = shop_coordinate[1]

    m = folium.Map(location=[latitude, longitude], zoom_start=16)

    folium.Marker([latitude, longitude], popup="Ваше местоположение").add_to(m)
    folium.Marker([latitude_shop, longitude_shop], popup=shop_coordinate[2]).add_to(m)

    m.save('shops.html')

    photo = FSInputFile('shops.html')
    yandex = f"https://yandex.ru/maps/?ll={longitude_shop}%2C{latitude_shop}&mode=routes&rtext={latitude}%2C{longitude}~{latitude_shop}%2C{longitude_shop}&rtt=auto"
    await callback.message.answer(
        f"Магазин '{shop_coordinate[2]}'\n Магазин бюджетного класса.Предоставляю ссылку на маршрут и интерактивную карту в формате .html\n {yandex}")
    await callback.message.answer_document(document=photo)
    shop_coordinate.clear()


@dp.callback_query(F.data == "Пятёрочка")
async def shop_work_pyaterka(callback: CallbackQuery):
    latitude = lat_lon[0]
    longitude = lat_lon[1]
    latitude_shop = shop_coordinate2[0]
    longitude_shop = shop_coordinate2[1]
    m = folium.Map(location=[latitude, longitude], zoom_start=16)

    folium.Marker([latitude, longitude], popup="Ваше местоположение").add_to(m)
    folium.Marker([latitude_shop, longitude_shop], popup=shop_coordinate2[2]).add_to(m)
    m.save('shops.html')
    photo = FSInputFile('shops.html')

    yandex = f"https://yandex.ru/maps/?ll={longitude_shop}%2C{latitude_shop}&mode=routes&rtext={latitude}%2C{longitude}~{latitude_shop}%2C{longitude_shop}&rtt=auto"
    await callback.message.answer(
        f"Магазин '{shop_coordinate2[2]}'\n Магазин бюджетного класса. Предоставляю ссылку на маршрут и интерактивную карту в формате .html\n {yandex}")
    await callback.message.answer_document(document=photo)
    shop_coordinate2.clear()


@dp.callback_query(F.data == "Магнит")
async def shop_work_magnit(callback: CallbackQuery):
    latitude = lat_lon[0]
    longitude = lat_lon[1]
    latitude_shop = shop_coordinate3[0]
    longitude_shop = shop_coordinate3[1]
    m = folium.Map(location=[latitude, longitude], zoom_start=16)

    folium.Marker([latitude, longitude], popup="Ваше местоположение").add_to(m)
    folium.Marker([latitude_shop, longitude_shop], popup=shop_coordinate3[2]).add_to(m)
    m.save('shops.html')
    photo = FSInputFile('shops.html')

    yandex = f"https://yandex.ru/maps/?ll={longitude_shop}%2C{latitude_shop}&mode=routes&rtext={latitude}%2C{longitude}~{latitude_shop}%2C{longitude_shop}&rtt=auto"
    await callback.message.answer(
        f"Магазин '{shop_coordinate3[2]}'\n Магазин бюджетного класса. Предоставляю ссылку на маршрут и интерактивную карту в формате .html\n {yandex}")
    await callback.message.answer_document(document=photo)
    shop_coordinate3.clear()


@dp.callback_query(F.data == "Перекрёсток" or F.data == 'Перекресток')
async def shop_work_perekrestok(callback: CallbackQuery):
    latitude = lat_lon[0]
    longitude = lat_lon[1]
    latitude_shop = shop_coordinate4[0]
    longitude_shop = shop_coordinate4[1]
    m = folium.Map(location=[latitude, longitude], zoom_start=16)

    folium.Marker([latitude, longitude], popup="Ваше местоположение").add_to(m)
    folium.Marker([latitude_shop, longitude_shop], popup=shop_coordinate4[2]).add_to(m)

    m.save('shops.html')
    photo = FSInputFile('shops.html')
    yandex = f"https://yandex.ru/maps/?ll={longitude_shop}%2C{latitude_shop}&mode=routes&rtext={latitude}%2C{longitude}~{latitude_shop}%2C{longitude_shop}&rtt=auto"
    await callback.message.answer(
        f"Магазин '{shop_coordinate4[2]}'\n Магазин среднего класса. Предоставляю ссылку на маршрут и интерактивную карту в формате .html\n {yandex}")
    await callback.message.answer_document(document=photo)
    shop_coordinate4.clear()


@dp.callback_query(F.data == "Дикси")
async def shop_work_diksi(callback: CallbackQuery):
    latitude = lat_lon[0]
    longitude = lat_lon[1]
    latitude_shop = shop_coordinate5[0]
    longitude_shop = shop_coordinate5[1]
    m = folium.Map(location=[latitude, longitude], zoom_start=16)

    folium.Marker([latitude, longitude], popup="Ваше местоположение").add_to(m)
    folium.Marker([latitude_shop, longitude_shop], popup=shop_coordinate5[2]).add_to(m)
    m.save('shops.html')
    photo = FSInputFile('shops.html')

    yandex = f"https://yandex.ru/maps/?ll={longitude_shop}%2C{latitude_shop}&mode=routes&rtext={latitude}%2C{longitude}~{latitude_shop}%2C{longitude_shop}&rtt=auto"
    await callback.message.answer(
        f"Магазин '{shop_coordinate5[2]}'\n Магазин бюджетного класса. Предоставляю ссылку на маршрут и интерактивную карту в формате .html\n {yandex}")
    await callback.message.answer_document(document=photo)
    shop_coordinate5.clear()


@dp.callback_query(F.data == "ВкусВилл")
async def shop_work_vkusvill(callback: CallbackQuery):
    latitude = lat_lon[0]
    longitude = lat_lon[1]
    latitude_shop = shop_coordinate6[0]
    longitude_shop = shop_coordinate6[1]
    m = folium.Map(location=[latitude, longitude], zoom_start=16)

    folium.Marker([latitude, longitude], popup="Ваше местоположение").add_to(m)
    folium.Marker([latitude_shop, longitude_shop], popup=shop_coordinate6[2]).add_to(m)
    m.save('shops.html')
    photo = FSInputFile('shops.html')

    yandex = f"https://yandex.ru/maps/?ll={longitude_shop}%2C{latitude_shop}&mode=routes&rtext={latitude}%2C{longitude}~{latitude_shop}%2C{longitude_shop}&rtt=auto"
    await callback.message.answer(
        f"Магазин '{shop_coordinate6[2]}'\n Магазин выше среднего класса. Предоставляю ссылку на маршрут и интерактивную карту в формате .html\n {yandex}")
    await callback.message.answer_document(document=photo)
    shop_coordinate6.clear()


@dp.callback_query(F.data == "Магнолия")
async def shop_work_magnoliya(callback: CallbackQuery):
    latitude = lat_lon[0]
    longitude = lat_lon[1]
    latitude_shop = shop_coordinate7[0]
    longitude_shop = shop_coordinate7[1]
    m = folium.Map(location=[latitude, longitude], zoom_start=16)

    folium.Marker([latitude, longitude], popup="Ваше местоположение").add_to(m)
    folium.Marker([latitude_shop, longitude_shop], popup=shop_coordinate7[2]).add_to(m)
    m.save('shops.html')
    photo = FSInputFile('shops.html')

    yandex = f"https://yandex.ru/maps/?ll={longitude_shop}%2C{latitude_shop}&mode=routes&rtext={latitude}%2C{longitude}~{latitude_shop}%2C{longitude_shop}&rtt=auto"
    await callback.message.answer(
        f"Магазин '{shop_coordinate6[2]}'\n Магазин выше люкс класса. Предоставляю ссылку на маршрут и интерактивную карту в формате .html\n {yandex}")
    await callback.message.answer_document(document=photo)
    shop_coordinate7.clear()


dp.run_polling(bot)
