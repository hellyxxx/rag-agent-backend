from sentence_transformers import SentenceTransformer
from torch import Tensor
import numpy as np

class Embedder:
    def __init__(self):
        self.model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2') # Вызываем модель-трансформера которая будет преобразовывать наш текст в числовые вектора, мы не будем постоянно ее передавать в обьект класса
    def get_embedding(self, text: str) -> np.ndarray: # Функция преобразования текста в числовой вектор
        return self.model.encode(text) # Вызываем метод encode() за счет модели в конструкторе
