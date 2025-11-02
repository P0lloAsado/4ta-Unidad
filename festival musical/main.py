from cantante import Cantante
from dj import DJ
from banda import Banda

def iniciar_festival(lista_artistas):
    print("\n" + "="*30)
    print(" ¡¡¡QUE COMIENCE EL FESTIVAL!!! ")
    print("="*30 + "\n")
    
    for artista in lista_artistas:
        artista.presentarse()
        artista.actuar()
        artista.despedirse()
        
        print("\n Fin de la actuación \n" + "-"*30)

def main():
    lista_artistas = []
    
    try:
        num_artistas = int(input("¿Cuántos artistas se presentarán en el festival? "))
    except ValueError:
        print("Entrada no válida. Se usará 1 artista.")
        num_artistas = 1

    for i in range(num_artistas):
        print(f"\n--- Datos del Artista #{i + 1} ---")
        
        while True:
            tipo = input("Tipo de artista (1: Cantante, 2: DJ, 3: Banda): ")
            if tipo in ('1', '2', '3'):
                break
            print("Opción no válida. Intente de nuevo.")

        nombre = input("Nombre: ")
        genero = input("Género musical: ")
        popularidad = int(input("Popularidad (1-100): "))

        if tipo == '1':
            cancion = input("Canción más popular: ")
            artista = Cantante(nombre, genero, popularidad, cancion)
        
        elif tipo == '2':
            estilo = input("Estilo de mezcla (ej: House, Techno): ")
            artista = DJ(nombre, genero, popularidad, estilo)
            
        elif tipo == '3':
            integrantes = int(input("Número de integrantes: "))
            artista = Banda(nombre, genero, popularidad, integrantes)

        lista_artistas.append(artista)

    iniciar_festival(lista_artistas)

if __name__ == "__main__":
    main()