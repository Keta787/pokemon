class GrafoPokemon:
    def __init__(self):
        # Base inicial simple
        self.grafo = {
            "bulbasaur": ["ivysaur"],
            "ivysaur": ["venusaur"],
            "venusaur": []
        }

    def mostrar(self):
        print("\n=== Grafo de Evolución ===")
        for p, ev in self.grafo.items():
            print(f"{p} -> {ev}")
        print(f"Total Pokémon: {len(self.grafo)}\n")

    def agregar(self, nombre, evoluciones=None):
        if nombre in self.grafo:
            print(f"{nombre} ya existe.")
            return
        self.grafo[nombre] = evoluciones or []
        print(f"{nombre} agregado.")

    def actualizar(self, nombre, nuevas):
        if nombre not in self.grafo:
            print(f"{nombre} no existe.")
            return
        self.grafo[nombre] = nuevas
        print(f"{nombre} actualizado.")

    def eliminar(self, nombre):
        if nombre not in self.grafo:
            print(f"{nombre} no existe.")
            return
        self.grafo.pop(nombre)
        for ev in self.grafo.values():
            if nombre in ev:
                ev.remove(nombre)
        print(f"{nombre} eliminado.")
