import json
from typing import Any

from groq.types.chat import ChatCompletion

from agents.bot import ask_rag_system
from data_base.functions import add_message, load_data_to_db
from tools.tools_function import call_tool


def process_response(response) -> None | str | int | Any: # Функция обработки ответа модели, принимает сырой объект ответа LLM в качестве параметра
    tool_calls: list = response.choices[0].message.tool_calls # response - объект ответа модели
                                                        # .choices - список возможных ответов (обычно один) [0] берем первый
                                                        # .message - хранит тело самого сообщения, то что сгенерировала модель
                                                        # .tool_calls - список где лежат конкретные команды для запуска функций, список создается автоматически ИИ, туда добавляются еще созданные тобой функции
    if tool_calls: # Проверяем не пустой ли список
        for tool_call in tool_calls: # Перебираем каждую команду со списка по-очереди
            name: str = tool_call.function.name # Текстовое название конкретной функции
                                                # tool_call.function - Это подобъект внутри команды вызова, который группирует всю информацию о конкретной функции — её имя и входные данные.
                                                # .name - строка в которой храниться точное описание функции
            args: dict = json.loads(tool_call.function.arguments) # Метод json.load() превращает настройки в словарь. ОБЯЗАТЕЛЬНО, все же приходит в JSON
                                                                # .arguments - содержащее текстовую JSON-строку с аргументами, которые ИИ подобрал
            result = call_tool(str(name), args or {}) # Функция вызова конкретных функций, передаем в нее имя функции и настройки функции
            return result # Возвращаем результат основной функции, должна вернуть вызов конкретной функции
    return response.choices[0].message.content # В ином случае возвращаем сообщение модели

while True: # Для того чтобы программа работала по кругу и не выключалась
    question = input('Вы: ') # Чтобы можно было вводить сообщения
    add_message(role=str('user'), content=str(question)) # Записывает сообщения в БД от пользователя
    history = load_data_to_db(n=100) # Подгружает последние 100 сообщений
    answer: ChatCompletion = ask_rag_system(question=question) # Передаем вопрос в функцию вызова RAG-системы(модели)
    result: None | str | int | Any = process_response(response=answer) # Вызываем функцию обработки ответа модели и передаем в нее ответ модели, если не найдет запрос функции вернет просто сообщение
    add_message(role=str('assistant'), content=str(result)) # Записывает сообщения в БД от модели
    print(F'Бот: {result}') # Принтим результат функции обработки ответа модели


