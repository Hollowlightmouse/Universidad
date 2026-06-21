import mysql.connector as msql
from mysql.connector import Error 

try:
    connection = msql.connect(
        host="localhost",
        port="3306",
        user="root",
        password=""
    )

    if connection.is_connected():
        cursor = connection.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS SistemaDeDistribucion")
        print("Base de datos creada exitosamente o ya existía.")

        cursor.execute("USE SistemaDeDistribucion")

        create_generos = """
        CREATE TABLE IF NOT EXISTS generos(
            i_id_genero INT PRIMARY KEY,
            v_descripcion VARCHAR(30) NOT NULL
        )
        """
        create_personas = """
        CREATE TABLE IF NOT EXISTS personas(
            i_id_personas INT PRIMARY KEY,
            v_nombre VARCHAR(30) NOT NULL,
            v_apellido VARCHAR(30) NOT NULL,
            i_id_genero INT NOT NULL,
            FOREIGN KEY (i_id_genero) REFERENCES generos(i_id_genero)
        )
        """
        create_tipoid = """
        CREATE TABLE IF NOT EXISTS TipoId(
            i_idTipoId INT PRIMARY KEY,
            v_nombreTipoDoc VARCHAR(100) NOT NULL
        )
        """
        cursor.execute(create_generos)
        print("SE HA CREADO O YA EXISTÍA LA TABLA DE GENEROS")
        cursor.execute(create_personas)
        print("SE HA CREADO O YA EXISTÍA LA TABLA DE PERSONAS")
        cursor.execute(create_tipoid)
        print("SE HA CREADO O YA EXISTÍA LA TABLA DE TIPOID")

except Error as e:
    print("Error al conectarse a MySQL:", e)
    
finally:
    if connection and connection.is_connected():
        cursor.close()
        connection.close()
        print("Conexión cerrada con la base de datos.")
