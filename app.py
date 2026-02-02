from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "5ef62a65c5ab66677f92f2a892de8671"
BASE_URL = "https://api.themoviedb.org/3"

@app.route("/")
def index():
    url = f"{BASE_URL}/movie/popular?api_key={API_KEY}&language=es-MX&page=1"
    response = requests.get(url)
    data = response.json()
    cineandos = data.get("results", [])[:10]
    return render_template("index.html", cineandos=cineandos)

@app.route("/search")
def search():
    query = request.args.get("query", "")
    url = f"{BASE_URL}/search/movie?api_key={API_KEY}&language=es-MX&query={query}"
    response = requests.get(url)
    data = response.json()
    resultados = data.get("results", [])
    return render_template("search.html", pelis=resultados, termino=query)

@app.route("/detalles/<int:id>")
def detalle(id):
    url = f"{BASE_URL}/movie/{id}?api_key={API_KEY}&language=es-MX"
    response = requests.get(url)
    data = response.json()

    reparto_url = f"{BASE_URL}/movie/{id}/credits?api_key={API_KEY}&language=es-MX"
    reparto_response = requests.get(reparto_url)
    reparto_data = reparto_response.json()
    reparto = reparto_data.get("cast")[:4]

    return render_template("detalle.html",cineando=data, reparto=reparto)

if __name__ == "__main__":
    app.run(debug=True)