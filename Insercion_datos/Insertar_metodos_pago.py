from Conexion import cursor, conexion

def insertar_metodos_pago():
    metodos = [
        ("Efectivo",),
        ("Tarjeta Crédito",),
        ("Tarjeta Débito",),
        ("Nequi",),
        ("Daviplata",),
        ("Transferencia",)
        ]
    
    for metodo in metodos:
        cursor.execute("""
                       INSERT INTO MetodosPago
                       (Nombre)
                       VALUES (?)
                       """,metodo)
        conexion.commit()
        print("Métodos de pago insertados")