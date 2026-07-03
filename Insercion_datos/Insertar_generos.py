from Conexion import cursor, conexion

def insertar_generos():
    generos = [
        ("Hombre",),
        ("Mujer",),
        ("Unisex",)
        ]
    
    for genero in generos:
        cursor.execute("""
                       INSERT INTO Generos
                       (Nombre)
                       VALUES (?)
                       """,genero)
        conexion.commit()
        print("Generos insertados")