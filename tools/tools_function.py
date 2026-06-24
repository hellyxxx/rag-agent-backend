import json
import random
from datetime import datetime
from typing import Any

import requests


def flip_coin() -> str:
    return random.choice(['Орел', 'Решка'])

def current_time() -> str:
    now = datetime.now()
    return now.strftime('%d/%m/%Y, %H:%M:%S')

def ask_for_sides() -> int:
    sides_input = int(input('Введите количество граней кубика: '))
    return sides_input

def roll_dice(sides) -> int:
    random_number = random.randint(1, sides)
    return random_number

def count_words(main) -> int:
    return len(main.split())

def get_weather(city: str) -> str:
    url = 'https://api.openweathermap.org/data/2.5/weather?q=' + city + '&units=metric&lang=ru&appid=79d1ca96933b0328e1c7e3e7a26cb347'
    data = requests.get(url=url).json()
    temperature = data['main']['temp']
    temperature_feels = data['main']['feels_like']
    return f'Город - {city}\nТемпература - {temperature}\nОщущается как - {temperature_feels}'

def current_day() -> str:
    today = datetime.today()
    return today.ctime()

def call_tool(tool_name: str, tool_input: dict) -> None | str | int | Any:
    if tool_name == 'current_time':
        return current_time()
    elif tool_name == 'flip_coin':
        return flip_coin()
    elif tool_name == 'roll_dice':
        sides = ask_for_sides()
        return roll_dice(sides)
    elif tool_name == 'get_weather':
        return get_weather(**tool_input)
    elif tool_name == 'current_day':
        return current_day()

