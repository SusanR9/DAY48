from flask import Flask, render_template, request 
app = Flask(__name__) 
# Sample student data 
students = [ 
    {"id": 1, "name": "Alice", "age": 20, "course": "Computer Science"}, 
    {"id": 2, "name": "Bob", "age": 22, "course": "Mechanical Engineering"}, 
] 
@app.route('/') 
def home(): 
    return render_template('index.html', students=students) 
@app.route('/add', methods=['GET', 'POST']) 
def add_student(): 
    if request.method == 'POST': 
        name = request.form['name'] 
        age = request.form['age'] 
        course = request.form['course'] 
        students.append({"id": len(students) + 1, "name": name, "age": int(age), 
"course": course}) 
    return render_template('add_student.html') 
if __name__ == '__main__': 
    app.run(debug=True) 