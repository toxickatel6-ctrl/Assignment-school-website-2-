from flask import Flask, render_template, request, redirect

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/trending')
def trending():
    return render_template('trending.html')


@app.route('/business')
def business():
    return render_template('business.html')


@app.route('/tech')
def tech():
    return render_template('tech.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        with open('users.txt', 'a') as file:
            file.write(username + "," + password + "\n")

        return redirect('/login')

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        with open('users.txt', 'r') as file:
            users = file.readlines()

        for user in users:
            saved_username, saved_password = user.strip().split(',')

            if username == saved_username and password == saved_password:
                return "Login Successful! Welcome to School News."

        return "Invalid username or password"

    return render_template('login.html')


if __name__ == '__main__':
    app.run(debug=True)