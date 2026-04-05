from flask import Flask, request, render_template
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/player', methods=['GET', 'POST'])
def player():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        age = request.form.get('age')
        file = request.files.get('image')
        if file:
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            # For simplicity, save data to a text file
            with open(os.path.join(app.config['UPLOAD_FOLDER'], 'players.txt'), 'a') as f:
                f.write(f'Name: {name}, Email: {email}, Age: {age}, Image: {filename}\n')
        return 'Player data submitted successfully!'
    return render_template('player.html')

@app.route('/coach', methods=['GET', 'POST'])
def coach():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        experience = request.form.get('experience')
        file = request.files.get('image')
        if file:
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            # Save data
            with open(os.path.join(app.config['UPLOAD_FOLDER'], 'coaches.txt'), 'a') as f:
                f.write(f'Name: {name}, Email: {email}, Experience: {experience}, Image: {filename}\n')
        return 'Coach data submitted successfully!'
    return render_template('coach.html')

if __name__ == '__main__':
    app.run(debug=True)