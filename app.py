
from flask import Flask, render_template, request, redirect
from database import db, Material, Extra, Impresora, Presupuesto

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        usuario = request.form["usuario"]
        password = request.form["password"]

        if usuario == "mauro" and password == "mauro.tima":
            return redirect("/presupuestos")

        if usuario == "thiago" and password == "thiago.tima":
            return redirect("/presupuestos")

    return render_template("login.html")


@app.route("/historial")
def historial():

    presupuestos_db = Presupuesto.query.all()

    return render_template(
        "historial.html",
        presupuestos=presupuestos_db
    )

@app.route("/presupuestos")
def presupuestos():

    materiales_db = Material.query.all()
    extras_db = Extra.query.all()
    impresoras_db = Impresora.query.all()

    return render_template(
        "presupuestos.html",
        materiales=materiales_db,
        extras=extras_db,
        impresoras=impresoras_db
    )

@app.route("/materiales", methods=["GET", "POST"])
def materiales():

    if request.method == "POST":

        nombre = request.form["nombre"]
        precio = float(request.form["precio"])

        nuevo_material = Material(
            nombre=nombre,
            precio_kg=precio
        )

        db.session.add(nuevo_material)
        db.session.commit()

        return redirect("/materiales")

    materiales_db = Material.query.all()

    return render_template(
        "materiales.html",
        materiales=materiales_db
    )



@app.route("/impresoras", methods=["GET", "POST"])
def impresoras():

    if request.method == "POST":

        nombre = request.form["nombre"]
        ubicacion = request.form["ubicacion"]

        nueva = Impresora(
            nombre=nombre,
            ubicacion=ubicacion
        )

        db.session.add(nueva)
        db.session.commit()

        return redirect("/impresoras")

    impresoras_db = Impresora.query.all()

    return render_template(
        "impresoras.html",
        impresoras=impresoras_db
    )

@app.route("/extras", methods=["GET", "POST"])
def extras():

    if request.method == "POST":

        nombre = request.form["nombre"]
        precio = float(request.form["precio"])

        nuevo_extra = Extra(
            nombre=nombre,
            precio=precio
        )

        db.session.add(nuevo_extra)
        db.session.commit()

        return redirect("/extras")

    extras_db = Extra.query.all()

    return render_template(
        "extras.html",
        extras=extras_db
    )

@app.route("/configuracion")
def configuracion():
    return render_template("configuracion.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)