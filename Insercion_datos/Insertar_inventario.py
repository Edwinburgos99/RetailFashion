import random
from Conexion import cursor, conexion

def insertar_inventario():

    # Obtener productos
    cursor.execute("SELECT IdProducto FROM Productos")
    productos = cursor.fetchall()

    # Obtener sucursales
    cursor.execute("SELECT IdSucursal FROM Sucursales")
    sucursales = cursor.fetchall()

    contador = 0

    for producto in productos:
        for sucursal in sucursales:

            stock_actual = random.randint(10, 150)
            stock_minimo = random.randint(5, 15)
            stock_maximo = 200

            cursor.execute("""
                INSERT INTO Inventario
                (IdProducto,
                 IdSucursal,
                 StockActual,
                 StockMinimo,
                 StockMaximo)

                VALUES (?,?,?,?,?)
            """,
            producto.IdProducto,
            sucursal.IdSucursal,
            stock_actual,
            stock_minimo,
            stock_maximo)

            contador += 1

    conexion.commit()

    print(f"{contador} registros insertados en Inventario")