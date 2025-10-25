import requests
class PokemonAPI:
    def __init__(self, url):
        self.url = url

    def construir_grafo(self, chain, grafo):
        nombre_actual = chain["species"]["name"]
        grafo[nombre_actual] = []

        for evolucion in chain["evolves_to"]:
            nombre_evolucion = evolucion["species"]["name"]
            grafo[nombre_actual].append(nombre_evolucion)
            self.construir_grafo(evolucion, grafo)

    def obtener_grafo(self):
        respuesta = requests.get(self.url)
        if respuesta.status_code != 200:
            print("Error al obtener datos:", respuesta.status_code)
            return None

        datos = respuesta.json()
        grafo = {}
        self.construir_grafo(datos["chain"], grafo)
        return grafo
