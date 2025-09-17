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
        cursor.execute("CREATE DATABASE IF NOT EXISTS ReservasDeCancha")
        print("Base de datos creada exitosamente o ya existía.")

        cursor.execute("USE ReservasDeCancha")

        # Tabla Roles
        create_roles = """
        CREATE TABLE IF NOT EXISTS Roles(
            idRol INT PRIMARY KEY,
            nombreRol VARCHAR(45) NOT NULL,
            descripcion VARCHAR(200) NOT NULL
        )
        """
        cursor.execute(create_roles)
        print("Tabla Roles creada o ya existía.")

        # Tabla TipoDocumentos
        create_tipodocumentos = """
        CREATE TABLE IF NOT EXISTS TipoDocumentos(
            idTipoDocumento INT PRIMARY KEY,
            nombreDocumento VARCHAR(20) NOT NULL,
            abreviatura VARCHAR(5) NOT NULL
        )
        """
        cursor.execute(create_tipodocumentos)
        print("Tabla TipoDocumentos creada o ya existía.")

        # Tabla Usuarios
        create_usuarios = """
        CREATE TABLE IF NOT EXISTS Usuarios(
            idUsuarios INT NOT NULL AUTO_INCREMENT,
            nombre VARCHAR(225) NOT NULL,
            apellido VARCHAR(225) NOT NULL,
            contraseña VARCHAR(222) NOT NULL,
            telefono VARCHAR(20),
            correo VARCHAR(225) NOT NULL UNIQUE,
            direccion VARCHAR(255) NOT NULL,
            Roles_idRole INT NOT NULL,
            TipoDocumentos_idTipoDocumento INT NOT NULL,
            PRIMARY KEY (idUsuarios, Roles_idRole, TipoDocumentos_idTipoDocumento),
            FOREIGN KEY (Roles_idRole) REFERENCES Roles(idRole),
            FOREIGN KEY (TipoDocumentos_idTipoDocumento) REFERENCES TipoDocumentos(idTipoDocumento)
        )
        """
        cursor.execute(create_usuarios)
        print("Tabla Usuarios creada o ya existía.")

        # Tabla TipoCancha
        create_tipocancha = """
        CREATE TABLE IF NOT EXISTS TipoCancha(
            idTipoCancha INT PRIMARY KEY,
            nombreTipo VARCHAR(60) NOT NULL
        )
        """
        cursor.execute(create_tipocancha)
        print("Tabla TipoCancha creada o ya existía.")

        # Tabla Canchas
        create_canchas = """
        CREATE TABLE IF NOT EXISTS Canchas(
            idcanchas INT NOT NULL AUTO_INCREMENT,
            nombre VARCHAR(225) NOT NULL,
            ubicacion VARCHAR(45) NOT NULL,
            precio_hora DECIMAL(10,2) NOT NULL,
            LimitePersonas VARCHAR(50) NOT NULL,
            TipoCancha_idTipoCancha INT NOT NULL,
            Estado TINYINT NOT NULL,
            PRIMARY KEY (idcanchas, TipoCancha_idTipoCancha),
            FOREIGN KEY (TipoCancha_idTipoCancha) REFERENCES TipoCancha(idTipoCancha)
        )
        """
        cursor.execute(create_canchas)
        print("Tabla Canchas creada o ya existía.")

        # Tabla Facturas
        create_facturas = """
        CREATE TABLE IF NOT EXISTS Facturas(
            idfacturas INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
            fecha_hora_emision DATETIME NOT NULL,
            numero_factura VARCHAR(45) NOT NULL,
            subtotal DECIMAL(10,2) NOT NULL,
            impuesto DECIMAL(10,2) NOT NULL,
            total DECIMAL(10,2) NOT NULL,
            metodo_pago VARCHAR(45) NOT NULL,
            estado_factura INT(1) NOT NULL,
            detalles TEXT NOT NULL
        )
        """
        cursor.execute(create_facturas)
        print("Tabla Facturas creada o ya existía.")

        # Tabla Pagos
        create_pagos = """
        CREATE TABLE IF NOT EXISTS Pagos(
            idpagos INT NOT NULL,
            fecha_hora_pago DATETIME NOT NULL,
            monto DECIMAL(10,2) NOT NULL,
            metodo_pago VARCHAR(45) NOT NULL,
            estado_pago INT(1) NOT NULL,
            referencia_pago VARCHAR(255) NOT NULL,
            facturas_idfacturas INT NOT NULL,
            facturas_idfacturas1 INT NOT NULL,
            PRIMARY KEY (idpagos, facturas_idfacturas, facturas_idfacturas1),
            FOREIGN KEY (facturas_idfacturas1) REFERENCES Facturas(idfacturas)
        )
        """
        cursor.execute(create_pagos)
        print("Tabla Pagos creada o ya existía.")

        # Tabla Reservas
        create_reservas = """
        CREATE TABLE IF NOT EXISTS Reservas(
            idreservas INT NOT NULL AUTO_INCREMENT,
            fecha_hora_inicio DATETIME NOT NULL,
            fecha_hora_fin DATETIME NOT NULL,
            estado INT(1),
            precioTotal DECIMAL(10,2),
            canchas_idcanchas1 INT NOT NULL,
            Usuarios_idUsuarios1 INT NOT NULL,
            pagos_idpagos INT NOT NULL,
            pagos_facturas_idfacturas INT NOT NULL,
            pagos_facturas_idfacturas1 INT NOT NULL,
            PRIMARY KEY (idreservas, canchas_idcanchas1, Usuarios_idUsuarios1, pagos_idpagos, pagos_facturas_idfacturas, pagos_facturas_idfacturas1),
            FOREIGN KEY (canchas_idcanchas1) REFERENCES Canchas(idcanchas),
            FOREIGN KEY (Usuarios_idUsuarios1) REFERENCES Usuarios(idUsuarios),
            FOREIGN KEY (pagos_idpagos, pagos_facturas_idfacturas, pagos_facturas_idfacturas1) REFERENCES Pagos(idpagos, facturas_idfacturas, facturas_idfacturas1)
        )
        """
        cursor.execute(create_reservas)
        print("Tabla Reservas creada o ya existía.")

        # Tabla DetalleReservas
        create_detallereservas = """
        CREATE TABLE IF NOT EXISTS DetalleReservas(
            idDetalleMovReserva INT NOT NULL,
            tipoMovimiento VARCHAR(45) NOT NULL,
            descripcion DATE NOT NULL,
            fechaActualizacion DATE NOT NULL,
            fechaCreacion VARCHAR(45),
            reservas_idreservas INT NOT NULL,
            reservas_canchas_idcanchas1 INT NOT NULL,
            reservas_Usuarios_idUsuarios1 INT NOT NULL,
            reservas_pagos_idpagos INT NOT NULL,
            reservas_pagos_facturas_idfacturas INT NOT NULL,
            reservas_pagos_facturas_idfacturas1 INT NOT NULL,
            PRIMARY KEY (idDetalleMovReserva, reservas_idreservas, reservas_canchas_idcanchas1, reservas_Usuarios_idUsuarios1, reservas_pagos_idpagos, reservas_pagos_facturas_idfacturas, reservas_pagos_facturas_idfacturas1),
            FOREIGN KEY (reservas_idreservas, reservas_canchas_idcanchas1, reservas_Usuarios_idUsuarios1, reservas_pagos_idpagos, reservas_pagos_facturas_idfacturas, reservas_pagos_facturas_idfacturas1)
                REFERENCES Reservas(idreservas, canchas_idcanchas1, Usuarios_idUsuarios1, pagos_idpagos, pagos_facturas_idfacturas, pagos_facturas_idfacturas1)
        )
        """
        cursor.execute(create_detallereservas)
        print("Tabla DetalleReservas creada o ya existía.")

        # Tabla MovimientosFacturas
        create_movimientosfacturas = """
        CREATE TABLE IF NOT EXISTS MovimientosFacturas(
            idMovimientosFactura INT NOT NULL,
            tipoMovimiento VARCHAR(45),
            fechaCreacion DATE,
            fechaActualizacion DATE NOT NULL,
            Facturas_idfacturas INT NOT NULL,
            PRIMARY KEY (idMovimientosFactura, Facturas_idfacturas),
            FOREIGN KEY (Facturas_idfacturas) REFERENCES Facturas(idfacturas)
        )
        """
        cursor.execute(create_movimientosfacturas)
        print("Tabla MovimientosFacturas creada o ya existía.")

except Error as e:
    print("Error al conectarse a MySQL:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Conexión cerrada con la base de datos.")