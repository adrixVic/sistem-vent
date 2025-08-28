from flask import Flask, jsonify
from flask_cors import CORS

# Crear la instancia de la aplicación
app = Flask(__name__)

# Habilitar CORS para que React pueda comunicarse con Flask
CORS(app)

# Ruta principal
@app.route('/api/data', methods=['GET'])
def get_data():
    return jsonify({"message": "¡Hola desde Flask!"})

# Arrancar la aplicación
if __name__ == '__main__':
    app.run(debug=True)