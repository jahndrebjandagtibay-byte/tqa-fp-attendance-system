from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Welcome to the Student Attendance Management System</h1><p>App Skeleton is running successfully!</p>"

if __name__ == '__main__':
    app.run(debug=True)
