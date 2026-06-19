import os
import json

# 📁 Create folders if not exist
def create_directories():
    folders = [
        "data/raw",
        "data/processed",
        "outputs",
        "models"
    ]
    for folder in folders:
        os.makedirs(folder, exist_ok=True)


# 💾 Save text data
def save_text(file_path, data_list):
    with open(file_path, "w", encoding="utf-8") as f:
        for item in data_list:
            f.write(item + "\n\n")


# 📖 Load text data
def load_text(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read().split("\n\n")


# 💾 Save JSON
def save_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


# 📖 Load JSON
def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


# 🧹 Remove empty or very short articles
def filter_articles(articles, min_length=200):
    return [a for a in articles if len(a.strip()) > min_length]