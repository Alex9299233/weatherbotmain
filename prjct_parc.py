import requests
from bs4 import BeautifulSoup

def sity(city):
    global temperature, sign, weather_text, wind, wet, sunrise, sunset, text_w
    url = f'https://yandex.ru/pogoda/ru/{city}'

    session = requests.Session()

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
    }

    try:
        response = session.get(url, headers=headers)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "lxml")

            data = soup.find('div', class_='AppLayoutCommon_overlay__h5IHD')
            temperature = data.find('span', class_="AppFactTemperature_value__2qhsG")
            sign = data.find('span', class_="AppFactTemperature_sign__1MeN4 AppFactTemperature_attr__8pcxc")
            weather_text = data.find('p', class_="AppFact_warning__8kUUn")
            wind = data.find('li', class_="AppFact_details__item__QFIXI")
            wet = data.find_all('li', class_="AppFact_details__item__QFIXI")
            sunrise = soup.find('div', class_="AppForecastDayDuration_text__5jxpv")
            sunset = soup.find_all('div', class_="AppForecastDayDuration_text__5jxpv")
            text_w = soup.find('span', class_="AppFact_feels__IJoel AppFact_feels_withYesterday__yE440")

            sign = str(sign)
            wind = str(wind)
            wet = str(wet[2])
            temperature = str(temperature)
            weather_text = str(weather_text)
            sunrise = str(sunrise)
            sunset = str(sunset[2])
            text_w = str(text_w)

            temperature = temperature.replace("<span", "")
            temperature = temperature.replace("</span>", "")
            temperature = temperature.replace('class="AppFactTemperature_value__2qhsG">', "")

            sign = sign.replace("<span", "")
            sign = sign.replace("</span>", "")
            sign = sign.replace('class="AppFactTemperature_sign__1MeN4 AppFactTemperature_attr__8pcxc">', "")

            weather_text = weather_text.replace("<p", "")
            weather_text = weather_text.replace("</p>", "")
            weather_text = weather_text.replace('aria-hidden="true" class="AppFact_warning__8kUUn">', "")

            wind = wind.replace("<li", "")
            wind = wind.replace("</li>", "")
            wind = wind.replace('class="AppFact_details__item__QFIXI"><span class="AppFact_details__icon_wrap__c5Dsl"><svg class="style_icon__utnVg AppFact_details__icon__d7iOt" fill="none" role="presentation" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 16 16" xmlns="http://www.w3.org/2000/svg"><path d="M7 3.5S9.8 3 9.8 5.4C9.7 7.2 7.4 7 7.4 7H4.8m6.8-1s1.8-.3 1.8 1.2-1.3 1.5-1.3 1.5h-1.3m-3.4 3.8s2 .1 2-1.4c0-1.4-2-1.4-2-1.4H2.6"></path></svg></span>', "")

            wet = wet.replace("<li", "")
            wet = wet.replace("</li>", "")
            wet = wet.replace('class="AppFact_details__item__QFIXI"><span class="AppFact_details__icon_wrap__c5Dsl"><svg class="style_icon__utnVg AppFact_details__icon__d7iOt" fill="none" role="presentation" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 16 16" xmlns="http://www.w3.org/2000/svg"><path d="M8 2.5C22 17-6 17 8 2.5m2 6.9q0 1.4-1.4 2"></path></svg></span>', "")

            sunrise = sunrise.replace("<div", "")
            sunrise = sunrise.replace("</div>", "")
            sunrise = sunrise.replace(' class="AppForecastDayDuration_text__5jxpv">', "")

            sunset = sunset.replace("<div", "")
            sunset = sunset.replace("</div>", "")
            sunset = sunset.replace(' class="AppForecastDayDuration_text__5jxpv">', "")

            text_w = text_w.replace("<span", "")
            text_w = text_w.replace("</span>", "")
            text_w = text_w.replace(' class="AppFact_feels__IJoel AppFact_feels_withYesterday__yE440">Ощущается как', "")

            print(text_w)

        else:
            print(f"Ошибка запроса: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Произошла ошибка при выполнении запроса: {e}")
    return temperature, sign, weather_text, wind, wet, sunrise, sunset, text_w

def sports(city):
    global temperature, wet
    url = f'https://yandex.ru/pogoda/ru/{city}'

    session = requests.Session()

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
    }

    try:
        response = session.get(url, headers=headers)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "lxml")

            data = soup.find('div', class_='AppLayoutCommon_overlay__h5IHD')
            temperature = data.find('span', class_="AppFactTemperature_value__2qhsG")
            wet = data.find_all('li', class_="AppFact_details__item__QFIXI")
            uf_index = soup.select_one('div[role="tabpanel"][id="tabpanel-watersports"]')

            wet = str(wet[2])
            temperature = str(temperature)
            uf_index = str(uf_index)

            temperature = temperature.replace("<span", "")
            temperature = temperature.replace("</span>", "")
            temperature = temperature.replace('class="AppFactTemperature_value__2qhsG">', "")

            wet = wet.replace("<li", "")
            wet = wet.replace("</li>", "")
            wet = wet.replace('class="AppFact_details__item__QFIXI"><span class="AppFact_details__icon_wrap__c5Dsl"><svg class="style_icon__utnVg AppFact_details__icon__d7iOt" fill="none" role="presentation" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" viewbox="0 0 16 16" xmlns="http://www.w3.org/2000/svg"><path d="M8 2.5C22 17-6 17 8 2.5m2 6.9q0 1.4-1.4 2"></path></svg></span>', "")

            print(uf_index)

        else:
            print(f"Ошибка запроса: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Произошла ошибка при выполнении запроса: {e}")
    return temperature, wet

def dachas(city):
    url = f'https://yandex.ru/pogoda/ru/{city}'

    session = requests.Session()

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
    }

    try:
        response = session.get(url, headers=headers)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "lxml")

            data = soup.find('div', class_='AppLayoutCommon_overlay__h5IHD')
            text = data.find('span', class_="AppFactTemperature_value__2qhsG")
            name = str(text)
            name = name.replace("<span", "")
            name = name.replace("</span>", "")
            yes = name.replace('class="AppFactTemperature_value__2qhsG">', "")

            print(yes)

        else:
            print(f"Ошибка запроса: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Произошла ошибка при выполнении запроса: {e}")
    return

def fishes(water):
    url = f'https://yandex.ru/pogoda/ru/{water}'

    session = requests.Session()

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
    }

    try:
        response = session.get(url, headers=headers)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "lxml")

            data = soup.find('div', class_='AppLayoutCommon_overlay__h5IHD')
            text = data.find('span', class_="AppFactTemperature_value__2qhsG")
            name = str(text)
            name = name.replace("<span", "")
            name = name.replace("</span>", "")
            yes = name.replace('class="AppFactTemperature_value__2qhsG">', "")

            print(yes)

        else:
            print(f"Ошибка запроса: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Произошла ошибка при выполнении запроса: {e}")
    return