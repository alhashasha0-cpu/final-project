from flask import Flask, render_template, request
import csv, os

app = Flask(__name__)
FILE_NAME = "users.csv"

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode="w", newline='', encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["username", "password"])

@app.route('/')
def home():
    return render_template('index.html', message='')

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']

    with open(FILE_NAME, mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] == username:
                return render_template('index.html', message='⚠️ اسم المستخدم موجود بالفعل!')

    with open(FILE_NAME, mode="a", newline='', encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([username, password])

    return render_template('index.html', message='✅ تم التسجيل بنجاح!')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    with open(FILE_NAME, mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] == username and row[1] == password:
                return render_template('index.html', message=f'🎉 أهلاً بك يا {username}!')

    return render_template('index.html', message='❌ اسم المستخدم أو كلمة المرور غير صحيحة!')

if __name__ == "__main__":
    app.run(debug=True)
