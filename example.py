from flask import Flask, make_response, render_template, request

# Это callable WSGI-приложение
app = Flask(__name__)

list_users = [
    {"id": 1, "name": "mike"},
    {"id": 2, "name": "mishel"},
    {"id": 3, "name": "adel"},
    {"id": 4, "name": "keks"},
    {"id": 5, "name": "kamila"},
]

@app.get("/")
def hello_get():
    return "Hello GET!"

@app.post("/")
def hello_post():
    return "Hello POST!"

@app.post('/users')
def users():
    my_response = make_response("<h2>Hello World! </h2>")
    my_response.headers['Content-Type'] = "text/html"
    my_response.headers['Author'] = "Soso4eck"
    return my_response

@app.route('/user/<name>')
def hello_user(name):
    return render_template("index.html", name=name)

@app.get('/users')
def hello_users():
    query = request.args.get('query');
    current_users = [user for user in list_users if query in user["name"]]
    return render_template("users.html", users=current_users, search =query)



