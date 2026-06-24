from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv() # Проанализирует файл .env, а затем загружает все найденные переменные в качестве переменных окружения.
api_key = os.getenv('GROQ_API_KEY') # Создать переменную и передать в нее переменную окружения с API-ключем
client = Groq(api_key=api_key) # Передать API-ключ в качестве аргумента объекта класса Groq

MODEL_NAME='llama-3.3-70b-versatile' # Указываем имя модели которую будем использовать, оно не рандомное