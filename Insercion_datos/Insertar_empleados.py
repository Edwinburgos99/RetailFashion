from faker import Faker
import random
from Conexion import cursor, conexion

def insertar_empleados():

    fake = Faker("es_CO")

    documentos = set()

    cargos = (
        ["Gerente"] * 10 +
        ["Subgerente"] * 10 +
        ["Cajero"] * 20 +
        ["Vendedor"] * 60 +
        ["Auxiliar de Bodega"] * 20
    )

    random.shuffle(cargos)

    for cargo in cargos:

        documento = str(random.randint(100000000,1999999999))

        while documento in documentos:
            documento = str(random.randint(100000000,1999999999))

        documentos.add(documento)

        nombre = fake.first_name()
        apellido = fake.last_name()

        fecha_ingreso = fake.date_between(
            start_date='-8y',
            end_date='today'
        )

        if cargo == "Gerente":
            salario = random.randint(5000000,7000000)

        elif cargo == "Subgerente":
            salario = random.randint(3500000,4500000)

        elif cargo == "Vendedor":
            salario = random.randint(1800000,2500000)

        elif cargo == "Cajero":
            salario = random.randint(1700000,2200000)

        else:
            salario = random.randint(1600000,2000000)

        # ESTA PARTE DEBE ESTAR DENTRO DEL FOR
        idSucursal = random.randint(1,10)

        cursor.execute("""
            INSERT INTO Empleados
            (Documento,Nombre,Apellido,Cargo,FechaIngreso,Salario,IdSucursal,Activo)

            VALUES (?,?,?,?,?,?,?,?)
        """,
        documento,
        nombre,
        apellido,
        cargo,
        fecha_ingreso,
        salario,
        idSucursal,
        1)

    # SOLO UN COMMIT AL FINAL
    conexion.commit()

    print("120 empleados insertados correctamente")