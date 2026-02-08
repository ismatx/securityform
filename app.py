import sqlite3
from flask import Flask, render_template, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__, template_folder='.')

# --- CONFIGURATION BASE DE DONNÉES ---
DB_NAME = "secure_users.db"

def init_db():
    """Initialise DB, crée compte admin sécurisé par défaut (admin/1234)"""
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        # Création table
        c.execute('''CREATE TABLE users 
                     (username TEXT PRIMARY KEY, password_hash TEXT)''')
        
        # Ajout  admin 
        # stockage crypté
        pwd_hash = generate_password_hash("1234")
        c.execute("INSERT INTO users VALUES (?, ?)", ("admin", pwd_hash))
        
        conn.commit()
        conn.close()
        print("Base de données sécurisée initialisée.")

# --- ROUTES ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    # REQUÊTE PRÉPARÉE (pour empêcher l'injection SQL)
    c.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
    user = c.fetchone()
    conn.close()

    if user:
        stored_hash = user[0]
        # Vérification cryptographique du hash
        if check_password_hash(stored_hash, password):
            return jsonify({"status": "success", "message": "Vous êtes connecté (Secure)"})
    
    return jsonify({"status": "error", "message": "Erreur. Identifiants invalides."})

@app.route('/add_user', methods=['POST'])
def add_user():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"status": "error", "message": "Champs vides"})

    # HACHAGE DU NOUVEAU MOT DE PASSE (salting automatique)
    hashed_pwd = generate_password_hash(password)

    try:
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute("INSERT INTO users VALUES (?, ?)", (username, hashed_pwd))
        conn.commit()
        conn.close()
        return jsonify({"status": "success", "message": "Compte ajouté et sécurisé !"})
    except sqlite3.IntegrityError:
        return jsonify({"status": "error", "message": "Cet identifiant existe déjà."})

if __name__ == '__main__':
    init_db()
    app.run(debug=True)