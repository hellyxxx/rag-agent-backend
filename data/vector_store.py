import chromadb # Импортируем фрэймворк для работы с векторными БД
import numpy as np

class VectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=r"C:\Users\artyk\OneDrive\Python's projects\MyFirstAIAgent\chroma_data_base") # Передаем путь где будет лежать наша БД
        self.collection = self.client.get_or_create_collection('my_first_rag_collection') # Даем ей название
    def add_documents(self, documents: list, embeddings: np.ndarray, metadata=None) -> None: # Функция добавляет документ в базу данных и ничего не возвращает
        ids = [] # Сюда будем добавлять айди, чтобы иметь уникальный номер каждого документа
        for x, _ in enumerate(documents): # За счет enumerate достает индексы, а сам документ нам не нужен, он у нас уже есть в списке documents
            ids.append(f"id_{x+1}") # Добавляем айди в пустой список, +1 делаем потому что пайтон считает с нуля
        self.collection.add(ids=ids, documents=documents, embeddings=embeddings, metadatas=metadata) # Функция ничего не возвращает, нам и не нужно, она только сохраняет
    def query(self, query_embedding: np.ndarray, n_results: int = 3) -> list: # Функция которая отвечает за поиск в БД, те самые 3-5 строчек, передаем в нее query_embedding-огромный массив данных со всеми векторами чанков из класса Embedder, n_results-количество похожих чанков
        results = self.collection.query(query_embeddings=query_embedding, n_results=n_results) # Вызываем метод query и передаем в нее все параметры
        return results['documents'][0] # query возвращает сложный вложенный словарь, а нам нужен список, для этого и создавалась эта функция
    def clear(self) -> None: # Метод очистки БД, если не очистить, там все перемешается
        self.client.delete_collection(name='my_first_rag_collection') # Удаляем старую коллекцию, указываем ее название
        self.collection = self.client.get_or_create_collection(name='my_first_rag_collection') # Создаем новую коллекцию заново с таким же названием
    def count(self) -> int: # Проверяем сколько документов в коллекции
        return self.collection.count() # Возвращаем количество документов
