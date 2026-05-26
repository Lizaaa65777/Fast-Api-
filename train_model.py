import pandas as pd
from surprise import SVD, Dataset, Reader
import joblib
import os
import zipfile
import urllib.request

url = "https://files.grouplens.org/datasets/movielens/ml-100k.zip"
zip_path = "ml-100k.zip"
extract_dir = "ml-100k"

# Скачиваем архив, если ещё нет
if not os.path.exists(zip_path):
    print("Скачиваем датасет...")
    urllib.request.urlretrieve(url, zip_path)

# Распаковываем, если папка не существует
if not os.path.exists(extract_dir):
    print("Распаковываем архив...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall('.')

# Читаем файл с рейтингами
data_file = os.path.join(extract_dir, 'u.data')
ratings = pd.read_csv(data_file, sep='\t', names=['user_id', 'movie_id', 'rating', 'timestamp'])

# Подготовка для surprise
reader = Reader(rating_scale=(1, 5))
data = Dataset.load_from_df(ratings[['user_id', 'movie_id', 'rating']], reader)

# Обучение модели
print("Обучаем SVD модель...")
model = SVD(n_factors=100, n_epochs=20, lr_all=0.005)
trainset = data.build_full_trainset()
model.fit(trainset)

# Сохранение
os.makedirs("ml_models", exist_ok=True)
joblib.dump(model, 'ml_models/svd_model.pkl')
print("✅ Модель сохранена в ml_models/svd_model.pkl")
