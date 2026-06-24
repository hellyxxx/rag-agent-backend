import fitz
import os
import numpy as np
from data.embedder import Embedder
from data.vector_store import VectorStore

os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1" # os.environ — это словарь всех переменных окружения системы. Через него можно передавать настройки программам без изменения их кода. HF_HUB_DISABLE_SYMLINKS_WARNING — переменная которую читает библиотека sentence-transformers при загрузке модели. Если она равна "1" — библиотека не выводит предупреждение про symlinks на Windows.

def extract_text_from_pdf(path: str) -> list[dict]: # Функция принимает источник
    full_pdf = fitz.open(path) # Открываем пдф файл, передаем туда источник (path='file.pdf')
    pages = [] # Сюда будем добавлять словарь с текстом, источником и номером страницы
    for x in range(full_pdf.page_count): # Пробегаемся по диапазону чтобы достать номер страницы, без него мы не сможем определить страницу
        page = full_pdf[x] # Берем страницу
        pages.append({'text': page.get_text(), # Добавляем текст страницы
                       'source': path, # Добавляем источник
                       'page': x+1})    # Добавляем номер страницы, +1 потому что индекс начинается с нуля
    return pages # Возвращаем список объектов, со словарями

def chunk_text(pages: list, chunk_size: int=500, chunk_overlap: int=50) -> list[dict]: # Функция принимает результат функции extract_text_from_pdf(path), размер чанка-насколько символов нарезается текст и сhunk_overlap - нахлест, сколько символов захватывает из предыдущего чанка
    results = [] # Сюда будем добавлять словари где вместо текста будет кусочек этого текста с указанием координат его символов [от:до]
    for page in pages: # Пробегаемся по списку страниц
        start = 0 # Старт = 0, потому что начинаем с первого символа, чтобы каждый раз начинали с первого символа, каждая страница это новый объект
        text = page['text'] # Вытащили текст
        while start < len(text): # Нарезаем страницу на чанки пока старт меньше чем длина текста, как только больше, завершается цикл
            end = start + chunk_size # Конец = старт + размеру чанка(500 символов у нас стоит) чтобы продолжать резать страницу прошлого символа
            results.append({'text':text[start:end], # Добавляем словарь в наш список, только теперь вместо текста будет кусочек этого текста с указанием координат его символов [от:до]
                            'source': page['source'], # Добавляем источник
                            'page': page['page']}) # Добавляем номер страницы с которого делали чанки
            start = end - chunk_overlap # Делаем нахлест, 50 символов в нашем случае, указано в параметре chunk_overlap
    return results # Возвращаем список обьектов с новыми словарями

def main() -> None: # Расписать каждую сточку, что, как и зачем
    embedder: Embedder = Embedder() # Заносим в переменную объект класса Embedder - инструмент для создания эмбеддингов, там лежит модель
    db: VectorStore = VectorStore() # Заносим в переменную объект класса VectorStore - это интерфейс работы для ChromaDB, сохранить, найти
    if db.count() > 0: # Проверяем есть ли в БД документы, если да, очищаем БД
        db.clear() # Очищаем БД
    print('Наполняю БД...')
    filename: str = r"C:\Users\artyk\OneDrive\Python's projects\MyFirstAIAgent\Manual Fuse 1+ 30W__260623_221716.pdf" # Имя файла или путь к файлу
    if not os.path.exists(filename): # Проверяет есть ли файл по этому пути, если нет, выводит ошибку
        print(f"Файл не найдем в папке проекта")
        return
    pages: list[dict] = extract_text_from_pdf(path = filename) # Переделываем пдф файл
    chunks: list[dict] = chunk_text(pages=pages, chunk_size=500, chunk_overlap=50) # Создаем чанки
    print('Создаем эмбеддинги...')
    raw_embeddings: list = [] # Пустой список куда будем добавлять векторы чанков
    for chunk in chunks: # Пробегаемся по списку чанков
        vector = embedder.get_embedding(chunk['text']) # Создали вектор только для текста, специально его вытянув
        raw_embeddings.append(vector) # Добавляем в пустой список, накапливаем пока не закончатся чанки
    embeddings: np.ndarray = np.array(raw_embeddings) # Превращаем список векторов в матрицу
    print('Запись...')
    text_documents: list = [] # Создаем пустой список куда будем добавлять текст, здесь будет только текст
    metadata_list: list = [] # Создаем пустой список куда будем добавлять метаданные, здесь будет все КРОМЕ текста
    for chunk in chunks: # Пробегаемся по списку чанков
        text_documents.append(chunk['text']) # Добавляем в список text_documents только текст
        meta = chunk.copy() # Создаем копию чанка чтобы не перезаписать случайно
        del meta['text'] # Удаляем из копии только текст, остается source и page
        metadata_list.append(meta) # Добавляем новый словарь с метаданными в список metadata_list
    db.add_documents(documents=text_documents, embeddings=embeddings, metadata=metadata_list) # Добавляем в БД список только с текстами, матрицу с векторами каждого чанка и список с метаданными
    print('Готово') # Также после каждого проделанного шага стоит принт, чтобы проще было понимать где именно случилась проблема
if __name__ == '__main__': # это защита от запуска при импорте, чтобы функция каждый раз не запускалась и не создавала БД
    main() # Выполниться только при прямом запуске файла