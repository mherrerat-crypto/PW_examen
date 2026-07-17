from flask import Flask, render_template, request


app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("principal.html")

@app.route("/ejercicio1", methods=["POST", "GET"])
def ejercicio1():
    nombre = None
    edad = None
    cantidad_tarro = None
    totalsdcto = None
    tarrounidad = 9000
    descuento = None
    descuento1 = 0.15
    descuento2 = 0.25
    descuentofinal = None


    if request.method == "POST":
        nombre = request.form["nombre"]
        edad = int(request.form["edad"])
        cantidad_tarro = int(request.form["cantidad_tarro"])

        totalsdcto = (cantidad_tarro * tarrounidad)

        if edad >= 18 and edad <= 30:
            descuento = (totalsdcto * descuento1)
            descuentofinal = (totalsdcto - descuento)
        elif edad > 30:
            descuento = (totalsdcto * descuento2)
            descuentofinal = (totalsdcto - descuento)
        else:
            descuento = 0
            descuentofinal = totalsdcto

    return render_template(
"ejercicio1.html",
        nombre = nombre,
        totalsdcto = totalsdcto,
        descuentofinal = descuentofinal,
        descuento = descuento,

        )

@app.route("/ejercicio2", methods=["POST", "GET"])
def ejercicio2():
    nombre = None
    contraseña = None
    resultado = None
    bienv1 = "Bienvenido Administrador Juan"
    bienv2 = "Bienvenido Usuario Pepe"
    mensaje = None

    if request.method == "POST":
        nombre = request.form["nombre"]
        contraseña = request.form["contraseña"]

        if nombre == "juan" and contraseña == "admin":
            resultado = bienv1
        elif nombre == "pepe" and contraseña == "user":
            resultado = bienv2
        else:
            mensaje = "Usuario o contrasña incorrecto"

    return render_template("ejercicio2.html", mensaje=mensaje, resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)