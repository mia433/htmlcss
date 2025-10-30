from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# Configurar base de datos SQLite
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Crear base de datos
db = SQLAlchemy(app)

# Modelo de Turno
class Turno(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    fecha = db.Column(db.String(10), nullable=False)  # YYYY-MM-DD
    hora = db.Column(db.String(5), nullable=False)    # HH:MM

# Crear la base de datos si no existe
with app.app_context():
    db.create_all()

# Ruta principal
@app.route('/')
def index():
    return render_template('index.html')

# API para guardar turno
@app.route('/turnos', methods=['POST'])
def guardar_turno():
    data = request.get_json()
    nombre = data.get('nombre')
    fecha = data.get('fecha')
    hora = data.get('hora')

    if not nombre or not fecha or not hora:
        return jsonify({'success': False, 'mensaje': 'Todos los campos son obligatorios.'}), 400

    nuevo_turno = Turno(nombre=nombre, fecha=fecha, hora=hora)
    db.session.add(nuevo_turno)
    db.session.commit()

    return jsonify({'success': True, 'mensaje': f'Turno reservado para {nombre} el {fecha} a las {hora}.'})

# API para ver todos los turnos (opcional)
@app.route('/turnos', methods=['GET'])
def obtener_turnos():
    turnos = Turno.query.all()
    resultados = [{'nombre': t.nombre, 'fecha': t.fecha, 'hora': t.hora} for t in turnos]
    return jsonify(resultados)

# Ejecutar la app
if __name__ == '__main__':
    app.run(debug=True)