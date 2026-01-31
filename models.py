import sqlite3

DB_NAME = "mecaapp.db"

def conectar():
    return sqlite3.connect(DB_NAME)

def crear_tabla():
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS solicitudes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            telefono TEXT,
            placa TEXT,
            cedula TEXT,
            problema TEXT,
            estado TEXT
        )
    """)
    con.commit()
    con.close()

def insertar_solicitud(nombre, telefono, placa, cedula, problema):
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        INSERT INTO solicitudes (nombre, telefono, placa, cedula, problema, estado)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (nombre, telefono, placa, cedula, problema, "Recibido"))
    con.commit()
    con.close()

def obtener_solicitudes():
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT * FROM solicitudes")
    datos = cur.fetchall()
    con.close()
    return datos

def obtener_por_placa_y_cedula(placa, cedula):
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        SELECT * FROM solicitudes
        WHERE placa = ? AND cedula = ?
    """, (placa, cedula))
    dato = cur.fetchone()
    con.close()
    return dato

def actualizar_estado(id_solicitud, nuevo_estado):
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        UPDATE solicitudes
        SET estado = ?
        WHERE id = ?
    """, (nuevo_estado, id_solicitud))
    con.commit()
    con.close()
   
   def crear_tabla_talleres():
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS talleres (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            slug TEXT UNIQUE NOT NULL,
            email TEXT,
            password TEXT
        )
    """)
    con.commit()
    con.close()
    crear_tabla_talleres()