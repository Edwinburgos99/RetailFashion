from faker import Faker
import random
from Conexion import cursor, conexion

def insertar_clientes():

    fake = Faker("es_CO")

    # Evita documentos repetidos
    documentos = set()

    for i in range(15000):

        documento = str(random.randint(100000000, 1999999999))

        while documento in documentos:
            documento = str(random.randint(100000000, 1999999999))

        documentos.add(documento)

        nombre = fake.first_name()
        apellido = fake.last_name()

        genero = random.choice(["Hombre", "Mujer"])

        fecha_nacimiento = fake.date_of_birth(
            minimum_age=18,
            maximum_age=75
        )

        ciudad = fake.city()

        departamento = random.choice([
            "Antioquia",
            "Valle del Cauca",
            "Cundinamarca",
            "Santander",
            "Atlántico",
            "Quindío",
            "Risaralda",
            "Tolima"
        ])

        telefono = fake.msisdn()[:10]

        correo = fake.email()

        fecha_registro = fake.date_between(
            start_date='-5y',
            end_date='today'
        )

        cursor.execute("""
        INSERT INTO Clientes
        (
            Documento,
            Nombre,
            Apellido,
            Genero,
            FechaNacimiento,
            Ciudad,
            Departamento,
            Telefono,
            Correo,
            FechaRegistro
        )
        VALUES (?,?,?,?,?,?,?,?,?,?)
        """,
        documento,
        nombre,
        apellido,
        genero,
        fecha_nacimiento,
        ciudad,
        departamento,
        telefono,
        correo,
        fecha_registro)

    conexion.commit()

    print("15000 clientes insertados correctamente")