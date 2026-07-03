import random
from Conexion import cursor, conexion

def insertar_productos():
    productos = {
        1: ["Camisa Oxford","Camisa Slim Fit","Camisa Formal","Camisa Casual"],
        2: ["Pantalón Chino","Pantalón Cargo","Pantalón Drill"],
        3: ["Jean Skinny","Jean Regular","Jean Slim"],
        4: ["Zapato Formal","Mocasín","Bota Casual"],
        5: ["Tenis Running","Tenis Lifestyle","Tenis Training"],
        6: ["Media Tobillera","Media Deportiva","Media Larga"],
        7: ["Boxer Algodón","Boxer Deportivo"],
        8: ["Blusa Casual","Blusa Elegante"],
        9: ["Vestido Largo","Vestido Casual"],
        10:["Chaqueta Denim","Chaqueta Cuero","Chaqueta Rompevientos"]
        }
    
    marcas = list(range(1,16))
    colores = list(range(1,13))
    tallas = list(range(1,15))
    generos = [1,2,3]

    contador = 1
    
    for categoria in productos:
        
        for nombre in productos[categoria]:
            
            for color in colores:
                
                for talla in tallas:
                    codigo = f"PRD-{contador:05d}"
                    marca = random.choice(marcas)
                    genero = random.choice(generos)
                    costo = random.randint(30000,180000)
                    precio = round(costo * random.uniform(1.5,2.4),-2)
                    cursor.execute("""
                                   INSERT INTO Productos
                                   (Codigo,
                                   Nombre,
                                   IdCategoria,
                                   IdMarca,
                                   IdColor,
                                   IdTalla,
                                   IdGenero,
                                   Costo,
                                   Precio,
                                   Activo)
                                   VALUES (?,?,?,?,?,?,?,?,?,?)
                                   """,
                                   codigo,
                                   nombre,
                                   categoria,
                                   marca,
                                   color,
                                   talla,
                                   genero,
                                   costo,
                                   precio,
                                   1)
                    
                    contador += 1
                    conexion.commit()
                    print(f"{contador-1} productos insertados")