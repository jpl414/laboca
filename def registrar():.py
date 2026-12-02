def registrar():

    print("========== REGISTRO ==========")

    nombre = input("Ingrese nombre: ")
    apellido = input("Ingrese apellido: ")
    dni = input("Ingrese DNI: ")
    celular = input("Ingrese celular: ")
    email = input("Ingrese email: ")
    contrasena = input("Ingrese contraseña: ")
    confirmar = input("Repita contraseña: "
    cod_usuario = input("ingrese su codigo de usuario (solo digitos): ")
        cursor.execute
    )
    if not cod_usuario.isdigit():
        print("El codigo de usuario debe contener solamente números enteros")
        cod_usuario = input("reingrese su codigo de usuario (solo digitos enteros): ")
    return
    
    if cod_usuario = 1:
        cursor.execute(
        "SELECT * FROM tabla_familia WHERE cod_usuario=1", (cod_usuario)
        )
    elif cod_usuario = 2:
        cursor.execute(
        "SELECT * FROM tabla_patente WHERE cod_usuario=2", (cod_usuario)
        )
    elif cod_usuario = 3:
        cursor.execute(
        "SELECT * FROM tabla_patente WHERE cod_usuario=3", (cod_usuario)
        )
    elif cod_usuario = 4:
        cursor.execute(
        "SELECT * FROM tabla_familia WHERE cod_usuario=4", (cod_usuario)
        )
    t
import sqlite3
# ==========================
# TABLA USUARIOS
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS Registrar(
    DNI TEXT PRIMARY KEY,
    Nombre TEXT,
    Apellido TEXT,
    Domicilio TEXT,
    Telefono TEXT,
    Cargo TEXT,
    Codigo TEXT,
    Contra TEXT
)
""")

# ==========================
# TABLA PATENTE
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS Patente(
    Codigo TEXT,
    Vendedor TEXT,
    Proveedor TEXT,
    Patente TEXT
)
""")

# ==========================
# TABLA FAMILIA
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS Familia(
    Codigo TEXT,
    Gerente TEXT,
    Cliente TEXT,
    Familia TEXT
)
""")

cursor.execute(
        "SELECT * FROM tabla_patente WHERE cod_usuario=?", (cod_usuario)
        resultado1 = cursor.fetchone()
    )
    if resultado1 is None:
        cursor.execute(
        "SELECT * FROM tabla_familia WHERE cod_usuario=?", (cod_usuario)
        resultado2 = cursor.fetchone()
    )
conexion.commit()

#BASADO EN EL COD_USUARIO

cod_usuario = input("Ingrese su codigo de usuario si tiene permiso de tener el seguimiento de la compra: ")

cursor.execute(
        "SELECT * FROM tabla_patente WHERE cod_usuario=?", (cod_usuario)
        resultado1 = cursor.fetchone()
    )
    if resultado1 is None:
        cursor.execute(
        "SELECT * FROM tabla_familia WHERE cod_usuario=?", (cod_usuario)
        resultado2 = cursor.fetchone()
    )
if resultado1 = cursor.fetchone():
    print("NO TIENE PERMISO PARA REALIZAR ESTA OPERACION")
    break

elif resultado2 = cursor.fetchone():
    print("SI TIENES PERMISO")

