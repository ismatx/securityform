# Secure Login Flask + SQLite

Application web de connexion sécurisée développée avec **Flask** et **SQLite**.  
Ce projet montre une implémentation simple des bonnes pratiques de sécurité backend : hashage des mots de passe et protection contre l’injection SQL.

---

## Objectif

Mettre en place un système d’authentification sécurisé avec :

- stockage chiffré des mots de passe  
- protection contre l’injection SQL  
- API Flask simple  
- base SQLite locale  
- interface web minimaliste  

---

## Choix techniques

### Backend
- **Flask** : framework Python léger pour API web
- **SQLite** : base locale simple pour démonstration
- **Werkzeug.security** : hashage et vérification des mots de passe

### Frontend
- HTML / CSS / JavaScript
- `fetch()` pour communiquer avec l’API Flask
- Interface login + ajout d’utilisateur

---

## Sécurité

### Hashage des mots de passe
Les mots de passe sont stockés de manière sécurisée avec hash + salt automatique :

## python
generate_password_hash(password)
check_password_hash(hash, password)

## compte admin par défaut créé au premier lancement :
username: admin
password: 1234

## Protection contre l’injection SQL
c.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
Initialisation automatique de la base

## Au premier lancement :
création de secure_users.db
création table users
ajout admin sécurisé

## Exécution du projet
1. Cloner le repo
git clone https://github.com/ismatx/secureformpyhmtl.git
cd secureformpyhmtl

2. Créer environnement virtuel
Linux :
python3 -m venv venv
source venv/bin/activate
Windows :
venv\Scripts\activate

3. Installer dépendances
pip install flask werkzeug

4. Lancer l’application
python app.py

Ouvrir ensuite :
http://127.0.0.1:5000

## Test
Connexion admin :
admin / 1234



Ajout d’utilisateur via bouton "Ajout Compte"
Les mots de passe sont hashés automatiquement.


