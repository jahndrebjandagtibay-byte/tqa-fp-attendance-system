from flask import Flask, render_template_string, request, jsonify, redirect, url_for
import sqlite3

app = Flask(__name__)

# 1. Database Setup & Seeding (10 Fake Records)
def init_db():
    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS students 
                 (id INTEGER PRIMARY KEY, name TEXT, attended INTEGER, total INTEGER)''')
    c.execute('''CREATE TABLE IF NOT EXISTS users 
                 (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT)''')
    
    # Check if empty, then seed
    c.execute("SELECT count(*) FROM students")
    if c.fetchone()[0] == 0:
        students = [
            ('Juan Dela Cruz', 8, 10), ('Maria Santos', 10, 10), ('Pedro Reyes', 5, 10),
            ('Ana Lopez', 9, 10), ('Jose Garcia', 2, 10), ('Liza Manalo', 7, 10),
            ('Mark Bautista', 10, 10), ('Elena Cruz', 4, 10), ('David Lim', 6, 10),
            ('Sarah Perez', 1, 10)
        ]
        c.executemany("INSERT INTO students (name, attended, total) VALUES (?, ?, ?)", students)
        
        # Seed Users (Admin and Instructor)
        c.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'Admin')")
        c.execute("INSERT INTO users (username, password, role) VALUES ('teacher', 'teach123', 'Instructor')")
        conn.commit()
    conn.close()

init_db()

# 2. HTML Templates
HOME_HTML = """
<h1>Student Attendance System</h1>
<p>Welcome! Role: {{ role }}</p>
<a href="/students">View Students (CRUD & Search)</a> | <a href="/login">Login</a>
"""

LOGIN_HTML = """
<h2>Login</h2>
<form method="POST">
    Username: <input type="text" name="username" required><br><br>
    Password: <input type="password" name="password" required><br><br>
    <button type="submit">Login</button>
</form>
<p style="color:red;">{{ error }}</p>
"""

STUDENTS_HTML = """
<h2>Student List</h2>
<form method="GET">
    Search: <input type="text" name="search" placeholder="Search by name">
    <button type="submit">Search</button>
</form>
<ul>
{% for s in students %}
    <li>{{ s[1] }} - Attendance: {{ s[2] }}/{{ s[3] }} ({{ (s[2]/s[3]*100)|round(1) }}%)</li>
{% endfor %}
</ul>
<h3>Add Student</h3>
<form method="POST" action="/add_student">
    Name: <input type="text" name="name" required>
    Attended: <input type="number" name="attended" min="0" required>
    Total: <input type="number" name="total" min="1" required>
    <button type="submit">Add</button>
</form>
"""

# 3. Routes & Logic
@app.route('/')
def home():
    return render_template_string(HOME_HTML, role="Guest")

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = sqlite3.connect('attendance.db')
        c = conn.cursor()
        c.execute("SELECT role FROM users WHERE username=? AND password=?", (username, password))
        user = c.fetchone()
        conn.close()
        if user:
            return f"<h1>Logged in successfully as {user[0]}!</h1><a href='/'>Go Home</a>"
        else:
            error = "Invalid credentials"
    return render_template_string(LOGIN_HTML, error=error)

@app.route('/students')
def students():
    search = request.args.get('search', '')
    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()
    if search:
        c.execute("SELECT * FROM students WHERE name LIKE ?", ('%'+search+'%',))
    else:
        c.execute("SELECT * FROM students")
    data = c.fetchall()
    conn.close()
    return render_template_string(STUDENTS_HTML, students=data)

@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form.get('name')
    attended = int(request.form.get('attended', 0))
    total = int(request.form.get('total', 1))
    if not name or attended < 0 or total < 1 or attended > total:
        return "Validation Error: Invalid input.", 400
    
    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()
    c.execute("INSERT INTO students (name, attended, total) VALUES (?, ?, ?)", (name, attended, total))
    conn.commit()
    conn.close()
    return redirect(url_for('students'))

# 4. JSON Endpoints
@app.route('/api/students', methods=['GET'])
def api_students():
    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()
    c.execute("SELECT id, name, attended, total FROM students")
    data = [{"id": r[0], "name": r[1], "attended": r[2], "total": r[3]} for r in c.fetchall()]
    conn.close()
    return jsonify(data)

@app.route('/api/students/<int:id>', methods=['GET'])
def api_student(id):
    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()
    c.execute("SELECT id, name, attended, total FROM students WHERE id=?", (id,))
    r = c.fetchone()
    conn.close()
    if r:
        return jsonify({"id": r[0], "name": r[1], "attended": r[2], "total": r[3]})
    return jsonify({"error": "Student not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
