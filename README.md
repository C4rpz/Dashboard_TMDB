# Mon projet Streamlit + MongoDB

Ce projet utilise **Streamlit**, **PyMongo**, **Pandas**, **Plotly**, **Requests** et **TQDM** pour créer une application interactive connectée à une base de données MongoDB Atlas.

---

## Prérequis

- Python ≥ 3.8  
- OpenSSL supportant TLS 1.2+ (nécessaire pour se connecter à MongoDB Atlas)  
- Accès réseau ouvert pour le port 27017  
- Votre IP autorisée dans **MongoDB Atlas → Network Access → IP Whitelist**

---

## Installation

1. **Créer un environnement virtuel :**
```bash
python -m venv .venv
```
2. **Activer l’environnement virtuel :**
```bash
.\.venv\Scripts\activate
```
3. **Installer les dépendances :**
```bash
pip install pymongo
pip install streamlit pandas plotly
pip install requests tqdm
```
4. **Lancer le streamlit :**
```bash
streamlit run app.py
```
