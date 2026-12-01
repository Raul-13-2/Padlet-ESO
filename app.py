from flask import Flask, render_template, jsonify, request, session
import requests
import csv

url = "https://docs.google.com/spreadsheets/d/1sfp7PK89RgPgktWJJDREiZKOrSq_W8Jzx020GBvuq0A/export?format=csv"
app = Flask(__name__)
app.secret_key = "ccb6db32602f6ffc58a864648610e39005aa55a753e77bc13eca862df58ca646"
app.json.ensure_ascii = False
ip_visitante = "Nadie entró en /prueba"
class Deure:
    def __init__(self, titol, deure, data):
        self.titol = titol
        self.fer = deure
        self.data = data
class User:
    def __init__(self, id):
        self.id = id

lineas = (linea.decode("utf-8") for linea in requests.get(url).iter_lines())
lector = csv.DictReader(lineas)
deures = [Deure(linea["Titol"], linea["Deure"], linea["Data"]) for linea in lector]

@app.route('/')
def index():
    lineas = (linea.decode("utf-8") for linea in requests.get(url).iter_lines())
    lector = csv.DictReader(lineas)
    deures = [Deure(linea["Titol"], linea["Deure"], linea["Data"]) for linea in lector]
    return render_template('index.html', deures=deures)

@app.route('/mates')
def mates():
    return render_template('mates.html')

@app.route('/chomik')
def chomik():
    return render_template('chomik.html')
@app.route("/prueba")
def prueba():
    global ip_visitante
    ip_visitante = request.headers.get('X-Forwarded-For', request.remote_addr)
    return "Pruebas"
@app.route("/ip")
def ip():
    return f"La ip del visitante es: {ip_visitante}"

@app.route("/api")
def api():
    lista = []
    for deure in deures:
        lista.append({"titol": deure.titol, "fer": deure.fer, "data": deure.data})
    return jsonify(lista)
@app.route("/Tarek-recetas")
def tarek_recetas():
    return render_template('Tarek-recetas.html')

if __name__ == '__main__':
    # Esto solo se ejecuta en tu ordenador con 'python app.py'
    app.run(debug=True)
