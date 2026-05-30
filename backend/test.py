import sqlite3
from datetime import datetime
from flask import Flask, jsonify
from flask_cors import CORS  # 1. On importe le module CORS

app = Flask(__name__)
CORS(app)  # 2. On autorise toutes les connexions externes sur notre API

import os  # Ajoute cette ligne tout en haut de ton fichier app.py avec les autres imports

def inserer_et_lire_db():
    conn = sqlite3.connect('test.db')
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS logs(id INTEGER PRIMARY KEY AUTOINCREMENT, heure TEXT)")
    
    # --- AJOUT : Lecture des logs du moteur C ---
    if os.path.exists("flux.txt"):
        with open("flux.txt", "r") as fichier:
            lignes_c = fichier.readlines()
        
        # On insère chaque ligne du C dans la base de données SQL
        for ligne in lignes_c:
            ligne_propre = ligne.strip() # On enlève les espaces et les sauts de ligne
            if ligne_propre:
                cur.execute("INSERT INTO logs (heure) VALUES (?)", (ligne_propre,))
        
        # Une fois lues et insérées, on vide le fichier flux.txt pour ne pas les lire en double
        open("flux.txt", "w").close()
    # ---------------------------------------------

    # On ajoute aussi le log classique de Python
    heure_actuelle = datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " [Moteur-Python]"
    cur.execute("INSERT INTO logs (heure) VALUES (?)", (heure_actuelle,))
    
    conn.commit()
    cur.execute("SELECT * FROM logs")
    donnees = cur.fetchall()
    conn.close()
    return donnees

@app.route('/api/logs', methods=['GET'])
def envoyer_logs():
    lignes = inserer_et_lire_db()
    return jsonify(lignes)

if __name__ == '__main__':
    print("Le serveur Python est demarre sur http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
