from flask import Flask, render_template
import json
import os

app = Flask(__name__)

@app.route('/')
def home():
    # قراءة البيانات ديناميكياً من ملف الـ JSON
    json_path = os.path.join(os.path.dirname(__file__), 'data.json')
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return render_template('index.html', students=data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)