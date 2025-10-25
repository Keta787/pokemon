from grafo import GrafoPokemon
from busqueda import busqueda_binaria
from api import PokemonAPI

def main():
    grafo_obj = GrafoPokemon()

    # API
    api_url = "https://pokeapi.co/api/v2/evolution-chain/1/"
    api = PokemonAPI(api_url)
    grafo_obj.grafo = api.obtener_grafo()

    grafo_obj.mostrar()

    # Buscar Pokémon
    lista = sorted(grafo_obj.grafo.keys())
    objetivo = "ivysaur"
    if busqueda_binaria(lista, objetivo):
        print(f"{objetivo} está en el grafo.")
    else:
        print(f"{objetivo} NO está en el grafo.")

if __name__ == "__main__":
    main()
