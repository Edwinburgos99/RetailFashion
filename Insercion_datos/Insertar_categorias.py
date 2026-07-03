from Conexion import cursor, conexion

def insertar_categorias():
    categorias = [
        ("Camisas","Prendas superiores"),
        ("Pantalones","Prendas inferiores"),
        ("Jeans","Jeans para hombre y mujer"),
        ("Zapatos","Calzado casual"),
        ("Tenis","Calzado deportivo"),
        ("Medias","Accesorios"),
        ("Boxer","Ropa interior"),
        ("Blusas","Prendas femeninas"),
        ("Vestidos","Vestidos para mujer"),
        ("Chaquetas","Prendas de abrigo"),
        ("Gorras","Accesorios"),
        ("Bolsos","Accesorios")
        ]

    for categoria in categorias:
        cursor.execute("""
                       INSERT INTO Categorias
                       (Nombre,Descripcion)
                       VALUES (?,?)
                       """,categoria)
        conexion.commit()
        print("Categorias insertadas correctamente")