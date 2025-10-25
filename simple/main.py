from grafo import GrafoPokemon
from busqueda import busqueda_binaria

def main():
    grafo = GrafoPokemon()
    grafo.mostrar()

    # Agregar Pokémon
    grafo.agregar("charmander", ["charmeleon"])
    grafo.mostrar()

    # Buscar Pokémon
    lista = sorted(grafo.grafo.keys())
    objetivo = "charmander"
    if busqueda_binaria(lista, objetivo):
        print(f"{objetivo} está en el grafo.")
    else:
        print(f"{objetivo} NO está en el grafo.")

if __name__ == "__main__":
    main()
