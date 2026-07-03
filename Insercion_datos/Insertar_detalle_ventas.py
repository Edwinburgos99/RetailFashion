import random
from Conexion import cursor, conexion

def insertar_detalle_ventas():

    # Obtener todas las ventas
    cursor.execute("SELECT IdVenta FROM Ventas")
    ventas = [x.IdVenta for x in cursor.fetchall()]

    # Obtener todos los productos
    cursor.execute("""
        SELECT IdProducto, Precio
        FROM Productos
    """)
    productos = cursor.fetchall()

    contador = 0

    for venta in ventas:

        # Cada venta tendrá entre 1 y 5 productos
        cantidad_productos = random.randint(1, 5)

        seleccion = random.sample(productos, cantidad_productos)

        for producto in seleccion:

            cantidad = random.randint(1, 3)

            precio = producto.Precio

            descuento = random.choice([0, 0, 0, 5000])

            subtotal = (precio * cantidad) - descuento

            cursor.execute("""
                INSERT INTO DetalleVenta
                (
                    IdVenta,
                    IdProducto,
                    Cantidad,
                    PrecioUnitario,
                    Descuento,
                    Subtotal
                )

                VALUES (?,?,?,?,?,?)
            """,

            venta,
            producto.IdProducto,
            cantidad,
            precio,
            descuento,
            subtotal)

            contador += 1

    conexion.commit()

    print(f"{contador} detalles de venta insertados correctamente")