from Conexion import cursor, conexion

def insertar_proveedores():
    proveedores = [
        ("Textiles Andinos","Bogotá","6011111111","ventas@textilesandinos.com"),
        ("Moda Nacional","Medellín","6042222222","contacto@modanacional.com"),
        ("Importadora Fashion","Cali","6023333333","info@importadorafashion.com"),
        ("Calzado Premium","Bucaramanga","6074444444","ventas@calzadopremium.com"),
        ("Ropa Total","Barranquilla","6055555555","contacto@ropatotal.com")
        ]
    
    for proveedor in proveedores:
        cursor.execute("""
                       INSERT INTO Proveedores
                       (Nombre,Ciudad,Telefono,Correo)
                       VALUES (?,?,?,?)
                       """,proveedor)
        conexion.commit()
        print("Proveedores insertados")