from Conexion import cursor, conexion

def insertar_colores():
    colores = [
        ("Negro",),
        ("Blanco",),
        ("Azul",),
        ("Rojo",),
        ("Gris",),
        ("Verde",),
        ("Amarillo",),
        ("Rosado",),
        ("Morado",),
        ("Café",),
        ("Beige",),
        ("Naranja",)
        ]
    
    for color in colores:
        cursor.execute("""
                       INSERT INTO Colores
                       (Nombre)
                       VALUES (?)
                       """,color)
        conexion.commit()
        print("Colores insertados")