from flask import Flask, render_template, jsonify, request
import requests
import csv
url = "https://docs.google.com/spreadsheets/d/1sfp7PK89RgPgktWJJDREiZKOrSq_W8Jzx020GBvuq0A/export?format=csv"
app = Flask(__name__)
app.json.ensure_ascii = False
ip_visitante = "Nadie entró en /prueba"
class deure:
    def __init__(self, titol, deure, data):
        self.titol = titol
        self.fer = deure
        self.data = data

lineas = (linea.decode("utf-8") for linea in requests.get(url).iter_lines())
lector = csv.DictReader(lineas)
deures = [deure(linea["Titol"], linea["Deure"], linea["Data"]) for linea in lector]

@app.route('/')
def index():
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
