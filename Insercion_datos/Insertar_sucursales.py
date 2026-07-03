from Conexion import cursor, conexion

def insertar_sucursales():
    sucursales = [
        ("Centro Bogotá","Bogotá","Cra 7 #15-20","6012345678","2018-01-15"),
        ("Unicentro Bogotá","Bogotá","Av 15 #124-30","6012345679","2019-04-20"),
        ("Chipichape","Cali","Centro Comercial Chipichape","6023456789","2020-02-10"),
        ("Cosmocentro","Cali","Centro Comercial Cosmocentro","6023456790","2021-03-18"),
        ("El Tesoro","Medellín","Centro Comercial El Tesoro","6044567890","2019-08-12"),
        ("Santafé Medellín","Medellín","Centro Comercial Santafé","6044567891","2018-11-05"),
        ("Buenavista","Barranquilla","Centro Comercial Buenavista","6055678901","2020-06-25"),
        ("Cacique","Bucaramanga","Centro Comercial Cacique","6076789012","2021-09-01"),
        ("Armenia Centro","Armenia","Carrera 14","6067890123","2022-01-15"),
        ("Tuluá Centro","Tuluá","Carrera 25","6022223344","2022-05-01")
        ]
    
    for sucursal in sucursales:
        cursor.execute("""
                       INSERT INTO Sucursales
                       (Nombre,Ciudad,Direccion,Telefono,FechaApertura)
                       VALUES (?,?,?,?,?)
                       """,sucursal)
        conexion.commit()
        print("Sucursales insertadas")