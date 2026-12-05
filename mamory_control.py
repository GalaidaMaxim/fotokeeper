import json
from pathlib import Path


class Memory:
    def __init__(self):
        self.photos = []
        file = Path("./data.txt")
        if file.exists():
            with open("./data.txt", "r", encoding="utf-8") as f:
                text = f.read()
                self.photos = json.loads(text)

    def save(self):
        text = json.dumps(self.photos)
        with open("./data.txt", "w", encoding="utf-8") as f:
            f.write(text)

    def add_photo(self, filename, name):
        photo = {"filename": filename, "name": name}
        self.photos.append(photo)
        self.save()