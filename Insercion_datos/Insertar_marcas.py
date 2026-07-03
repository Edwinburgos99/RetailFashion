from Conexion import cursor, conexion

def insertar_marcas():
    marcas = [
        ("Nike","Estados Unidos"),
        ("Adidas","Alemania"),
        ("Puma","Alemania"),
        ("Levi's","Estados Unidos"),
        ("Americanino","Colombia"),
        ("Chevignon","Francia"),
        ("Gef","Colombia"),
        ("Arturo Calle","Colombia"),
        ("Punto Blanco","Colombia"),
        ("Under Armour","Estados Unidos"),
        ("Reebok","Estados Unidos"),
        ("Tommy Hilfiger","Estados Unidos"),
        ("Lacoste","Francia"),
        ("Diesel","Italia"),
        ("Converse","Estados Unidos")
        ]
    
    for marca in marcas:
        cursor.execute("""
                       INSERT INTO Marcas
                       (Nombre,PaisOrigen)
                       VALUES (?,?)
                       """,marca)
        conexion.commit()
        print("Marcas insertadas")