from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def main():
    # Crear restaurante
    mi_restaurante = Restaurante("La Buena Mesa")

    # Crear productos
    platillo1 = Platillo("Lasaña", 8.5, 600)
    platillo2 = Platillo("Ensalada César", 5.0, 250)
    bebida1 = Bebida("Jugo de Naranja", 2.5, 300)
    bebida2 = Bebida("Café Americano", 1.8, 200)

    # Agregar productos al restaurante
    mi_restaurante.agregar_producto(platillo1)
    mi_restaurante.agregar_producto(platillo2)
    mi_restaurante.agregar_producto(bebida1)
    mi_restaurante.agregar_producto(bebida2)

    # Mostrar menú
    mi_restaurante.mostrar_menu()

if __name__ == "__main__":
    main()