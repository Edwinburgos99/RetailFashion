from faker import Faker
import random
from Conexion import cursor, conexion

def insertar_compras():

    fake = Faker("es_CO")

    # Obtener proveedores
    cursor.execute("SELECT IdProveedor FROM Proveedores")
    proveedores = [x.IdProveedor for x in cursor.fetchall()]

    contador = 0

    for i in range(5000):

        idProveedor = random.choice(proveedores)

        fecha = fake.date_between(
            start_date="-2y",
            end_date="today"
        )

        total = random.randint(500000,15000000)

        cursor.execute("""

        INSERT INTO Compras

        (IdProveedor,
        Fecha,
        Total)

        VALUES (?,?,?)

        """,

        idProveedor,
        fecha,
        total)

        contador += 1

    conexion.commit()

    print(f"{contador} compras insertadas correctamente")