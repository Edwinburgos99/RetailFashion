import random
from Conexion import cursor, conexion

def insertar_proveedor_producto():

    cursor.execute("SELECT IdProveedor FROM Proveedores")
    proveedores = [x.IdProveedor for x in cursor.fetchall()]

    cursor.execute("SELECT IdProducto, Costo FROM Productos")
    productos = cursor.fetchall()

    contador = 0

    for producto in productos:

        cantidad_proveedores = random.randint(1,3)

        seleccion = random.sample(proveedores, cantidad_proveedores)

        for proveedor in seleccion:

            costo = round(float(producto.Costo) * random.uniform(0.95,1.10),2)

            tiempo_entrega = random.randint(2,15)

            cursor.execute("""

            INSERT INTO ProveedorProducto
            (
                IdProveedor,
                IdProducto,
                CostoCompra,
                TiempoEntregaDias
            )

            VALUES (?,?,?,?)

            """,

            proveedor,
            producto.IdProducto,
            costo,
            tiempo_entrega)

            contador += 1

    conexion.commit()

    print(f"{contador} relaciones Proveedor-Producto creadas")