import os
import requests

folder = "data"

for file in os.listdir(folder):
    with open(os.path.join(folder, file), 'r', errors='ignore') as f:
        content = f.read()

    res = requests.post("http://127.0.0.1:5000/analyze", json={
        "filename": file,
        "content": content,
        "source": "local",
        "user": "admin"
    })

    print(res.json())