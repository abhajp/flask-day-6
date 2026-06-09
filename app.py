from flask import Flask, jsonify, request

app = Flask(__name__)

# Route 1 - Student Information
@app.route('/student')
def student():
    return jsonify({
        "name": "James",
        "age": 20,
        "branch": "Computer Science"
    })

# Route 2 - Course Information
@app.route('/course')
def course():
    return jsonify({
        "course_name": "Python Full Stack",
        "duration": "3 Months",
        "mode": "Online"
    })

# Route 3 - Trainer Information
@app.route('/trainer')
def trainer():
    return jsonify({
        "name": "John",
        "experience": "5 Years",
        "specialization": "Python Development"
    })

# Route 4 - Add Student
@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.get_json()

    return jsonify({
        "message": "Student Added Successfully"
    })

if __name__ == "__main__":
    app.run(debug=True)