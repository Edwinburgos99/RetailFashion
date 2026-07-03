from Conexion import cursor, conexion

def insertar_tallas():
    tallas = [
        ("XS",),
        ("S",),
        ("M",),
        ("L",),
        ("XL",),
        ("XXL",),
        ("28",),
        ("30",),
        ("32",),
        ("34",),
        ("36",),
        ("38",),
        ("40",),
        ("42",)
        ]
    
    for talla in tallas:
        cursor.execute("""
                       INSERT INTO Tallas
                       (Nombre)
                       VALUES (?)
                       """,talla)
        conexion.commit()
        print("Tallas insertadas")