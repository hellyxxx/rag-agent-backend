import numpy as np
from groq.types.chat import ChatCompletion
from config import client, MODEL_NAME
from data.embedder import Embedder
from data.vector_store import VectorStore
from data_base.functions import add_message
from tools.tools import tools
from prompts.prompts import SYSTEM_PROMPT

def ask_rag_system(question: str) -> ChatCompletion:
    embedder: Embedder = Embedder() # Заносим в переменную объект класса Embedder - инструмент для создания эмбеддингов, там лежит модель
    db: VectorStore = VectorStore() # Заносим в переменную объект класса VectorStore - это интерфейс работы для ChromaDB, сохранить, найти
    query_vector: np.ndarray = embedder.get_embedding(question) # Создаем вектор из вопроса пользователя
    query_result: list = db.query(query_embedding=query_vector, n_results=3) # Ищем в БД 3 самых близких по смыслу чанка
    context: str = '\n'.join(query_result) # Склеиваем 3 чанка в одну строку через перенос строки - это и будет контекст для LLM
    FINAL_PROMPT = SYSTEM_PROMPT.format(context=context) # Через метод .format() LLM получит текст с инструкцией и контекстом
    messages: list = [ # Формируем список сообщений для Groq
        {"role": "system", "content": FINAL_PROMPT}, # Передаем ему в контент промпт с инструкцией и контекстом
        {"role": "user", "content": question} # Передаем ему вопрос
    ]

    response: ChatCompletion = client.chat.completions.create( # client - объект соединения с Groq,
                                                # .chat - раздел для чат-моделей (есть ещё audio, images и тд)
                                                # .completions - раздел для генерации текста
                                                # .create() - метод который реально отправляет запрос
        model=MODEL_NAME, # Передаем сюда обьект класса Groq с его API-ключем
        messages=messages, # Передаем список словарей с role и content
        tools=tools, # Список инструментов которые может вызывать LLM
        temperature=0.0 # Указываем температуру (опционально)
    )

    bot_answer: str = response.choices[0].message.content or "" # response - объект ответа от Groq
                                                    # .choices — список возможных ответов (обычно один) [0] берем первый
                                                    # .message.content — достаём текст ответа из объекта сообщения
    add_message(role='assistant', content=bot_answer) # Сохраняем в БД-SQlite сообщения чтобы модель помнила предыдущие ответы

    return response # Возвращаем ответ модели