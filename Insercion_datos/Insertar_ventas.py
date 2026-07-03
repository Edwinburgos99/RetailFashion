from faker import Faker
import random
from Conexion import cursor, conexion

def insertar_ventas():

    fake = Faker("es_CO")

    # Obtener clientes
    cursor.execute("SELECT IdCliente FROM Clientes")
    clientes = [x.IdCliente for x in cursor.fetchall()]

    # Obtener empleados
    cursor.execute("SELECT IdEmpleado FROM Empleados")
    empleados = [x.IdEmpleado for x in cursor.fetchall()]

    # Obtener sucursales
    cursor.execute("SELECT IdSucursal FROM Sucursales")
    sucursales = [x.IdSucursal for x in cursor.fetchall()]

    # Obtener métodos de pago
    cursor.execute("SELECT IdMetodoPago FROM MetodosPago")
    metodos = [x.IdMetodoPago for x in cursor.fetchall()]

    for i in range(80000):

        subtotal = random.randint(50000, 700000)
        iva = round(subtotal * 0.19, 2)
        descuento = random.choice([0, 0, 0, 5000, 10000, 15000])
        total = subtotal + iva - descuento

        cursor.execute("""

        INSERT INTO Ventas

        (NumeroFactura,
        Fecha,
        IdCliente,
        IdEmpleado,
        IdSucursal,
        IdMetodoPago,
        Subtotal,
        IVA,
        Descuento,
        Total,
        Estado)

        VALUES (?,?,?,?,?,?,?,?,?,?,?)

        """,

        f"FAC-{100000+i}",
        fake.date_time_between(start_date="-2y", end_date="now"),
        random.choice(clientes),
        random.choice(empleados),
        random.choice(sucursales),
        random.choice(metodos),
        subtotal,
        iva,
        descuento,
        total,
        "Completada")

    conexion.commit()

    print("80000 ventas insertadas correctamente")