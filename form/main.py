from flask import Flask, render_template,request,redirect,url_for, session
import secrets
from bdd import insert_user, connect_user
app = Flask(__name__)
app.secret_key =secrets.token_hex(32) 
#####################################################################################################
@app.route('/')
def home():
    return render_template('index.html')
#####################################################################################################
@app.route('/menu')
def menu():
    return render_template('menu.html')
#####################################################################################################
@app.route('/signup')
def signup():
    return render_template('signup.html')
#####################################################################################################
@app.route('/save',methods = ['POST', 'GET'])
def save():
    if request.method == 'POST':
        donne = request.form
        name = donne.get('name')
        prenom = donne.get('prenom')
        username = donne.get('username')
        password = donne.get('password')
        insert_user(name,prenom,username,password)
        session['name'] = name
        session['prenom'] = prenom
        session['username'] = username
        session['password'] = password
        print(session)
        return render_template('index.html',username=username)
    else:
        print(session)
        return render_template('signup.html')
#####################################################################################################
@app.route('/login')
def login():
    return render_template('login.html')
#####################################################################################################
@app.route('/connecter', methods=['POST','GET'])
def connecter():
    if request.method == 'POST':
        donne = request.form
        username = donne.get('username')
        password = donne.get('password')
        
        if username!='' and password!='':
            connect_user(username,password)
            if username== connect_user(username) and password==connect_user(password):
                session['username'] = username
                session['password'] = password
                print(session)
                return render_template('index.html',username=username, password=password)
            else:
                message ='Aucun utilisateur trouvé'
        else:
            message = 'Erreur de connexion'
            return render_template('signup.html',message=message)
        
    else:
        print(session)
        return render_template('login.html')
#####################################################################################################

if __name__==('__main__'):
    app.run(debug=True)