from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
doctors = ["Dr. Ramesh - Cardiologist", "Dr. Priya - Dentist", "Dr. Kumar - General", "Dr. Anjali - Ortho"]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/home')
def home():
    return render_template('home.html', doctors=doctors)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        return redirect('/home')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        return redirect('/login')
    return render_template('register.html')

@app.route('/appointment', methods=['GET', 'POST'])
def appointment():
    if request.method == 'POST':
        name = request.form.get('name')
        doctor = request.form.get('doctor')
        date = request.form.get('date')
        return render_template('confirmation.html', name=name, doctor=doctor, date=date)
    return render_template('appointment.html', doctors=doctors)

@app.route('/confirmation')
def confirmation():
    return render_template('confirmation.html', name="Patient")

if __name__ == '__main__':
    app.run(debug=True)