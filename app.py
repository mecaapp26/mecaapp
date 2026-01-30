from flask import Flask, render_template, request, redirect, url_for
from models import (
    crear_tabla,
    insertar_solicitud,
    obtener_solicitudes,
    obtener_por_placa_y_cedula,
    actualizar_estado
)

app = Flask(__name__)
crear_tabla()

@app.route("/")
def index():
    return render_template("index.html")

# Registro de vehículo
@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        nombre = request.form["nombre"]
        telefono = request.form["telefono"]
        placa = request.form["placa"]
        cedula = request.form["cedula"]
        problema = request.form["problema"]

        insertar_solicitud(nombre, telefono, placa, cedula, problema)
        return render_template("confirmacion.html")

    return render_template("registro.html")

# Vista cliente
@app.route("/cliente", methods=["GET", "POST"])
def cliente():
    if request.method == "POST":
        placa = request.form["placa"]
        cedula = request.form["cedula"]

        resultado = obtener_por_placa_y_cedula(placa, cedula)

        if resultado:
            return render_template("resultado.html", datos=resultado)
        else:
            return render_template("cliente.html", error="No se encontró ningún registro con esa placa y cédula.")

    return render_template("cliente.html")

# Panel del taller
@app.route("/taller")
def taller():
    solicitudes = obtener_solicitudes()
    return render_template("taller.html", solicitudes=solicitudes)

# Cambiar estado
@app.route("/estado/<int:id>/<nuevo_estado>")
def cambiar_estado(id, nuevo_estado):
    actualizar_estado(id, nuevo_estado)
    return redirect(url_for("taller"))

if __name__ == "__main__":
    app.run(debug=True)