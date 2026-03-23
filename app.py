from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/promedio', methods=['POST'])
def calcular_promedio():
    datos = request.get_json()

    # Validaciones básicas
    if not datos:
        return jsonify({"error": "No se recibieron datos JSON"}), 400

    if 'nombre' not in datos or 'calificaciones' not in datos:
        return jsonify({"error": "Se requieren los campos 'nombre' y 'calificaciones'"}), 400

    nombre = datos['nombre']
    calificaciones = datos['calificaciones']

    if not isinstance(calificaciones, list) or len(calificaciones) == 0:
        return jsonify({"error": "El campo 'calificaciones' debe ser una lista con al menos un valor"}), 400

    if not all(isinstance(c, (int, float)) for c in calificaciones):
        return jsonify({"error": "Todas las calificaciones deben ser valores numéricos"}), 400

    promedio = sum(calificaciones) / len(calificaciones)

    respuesta = {
        "nombre": nombre,
        "calificaciones": calificaciones,
        "total_calificaciones": len(calificaciones),
        "promedio": round(promedio, 2)
    }

    return jsonify(respuesta), 200


if __name__ == '__main__':
    app.run(debug=True)
