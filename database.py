
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Material(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)

    precio_kg = db.Column(db.Float, nullable=False)


class Impresora(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)

    ubicacion = db.Column(db.String(100))

    electricidad_hora = db.Column(db.Float, default=0.03)

    mantenimiento_bajo = db.Column(db.Float, default=0.30)

    mantenimiento_medio = db.Column(db.Float, default=0.50)

    mantenimiento_alto = db.Column(db.Float, default=1.00)


class Extra(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)

    precio = db.Column(db.Float, nullable=False)


class Presupuesto(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    material = db.Column(db.String(100))

    gramos = db.Column(db.Float)

    horas = db.Column(db.Float)

    extras = db.Column(db.Float)

    ganancia = db.Column(db.Float)

    total_usd = db.Column(db.Float)

    total_uyu = db.Column(db.Float)

    impresora = db.Column(db.String(100))

    fecha = db.Column(db.String(50))


class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)

    usuario = db.Column(db.String(100), unique=True, nullable=False)

    password = db.Column(db.String(255), nullable=False)