from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        course TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")
    students = cur.fetchall()

    conn.close()

    return render_template("index.html", students=students)

@app.route('/add', methods=['GET','POST'])
def add_student():
    if request.method == 'POST':

        name = request.form['name']
        course = request.form['course']

        conn = sqlite3.connect("students.db")
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO students(name,course) VALUES(?,?)",
            (name,course)
        )

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template("add.html")

@app.route('/delete/<int:id>')
def delete_student(id):

    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)