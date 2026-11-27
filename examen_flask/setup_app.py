codigo = '''from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000

USUARIOS = {
    "juan": {"password": "admin", "rol": "Administrador"},
    "pepe": {"password": "user", "rol": "Usuario"},
}


def calcular_compra(edad: int, cantidad: int):
    total_sin_descuento = cantidad * PRECIO_TARRO

    if edad < 18:
        porcentaje_descuento = 0.0
    elif 18 <= edad <= 30:
        porcentaje_descuento = 0.15
    else:
        porcentaje_descuento = 0.25

    descuento = total_sin_descuento * porcentaje_descuento
    total_a_pagar = total_sin_descuento - descuento

    return {
        "total_sin_descuento": total_sin_descuento,
        "descuento": descuento,
        "total_a_pagar": total_a_pagar,
    }


def verificar_credenciales(nombre: str, contrasena: str) -> str:
    usuario = USUARIOS.get(nombre)
    if usuario and usuario["password"] == contrasena:
        return f"Bienvenido {usuario['rol']} {nombre}"
    return "Usuario o contraseña incorrectos"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad = int(request.form.get("edad", 0))
        cantidad = int(request.form.get("cantidad", 0))

        calculo = calcular_compra(edad, cantidad)
        resultado = {
            "nombre": nombre,
            "total_sin_descuento": calculo["total_sin_descuento"],
            "descuento": calculo["descuento"],
            "total_a_pagar": calculo["total_a_pagar"],
        }

    return render_template("ejercicio1.html", resultado=resultado)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        contrasena = request.form.get("contrasena", "")
        mensaje = verificar_credenciales(nombre, contrasena)

    return render_template("ejercicio2.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)
'''

with open("examen_flask.py", "w", encoding="utf-8") as f:
    f.write(codigo.lstrip())