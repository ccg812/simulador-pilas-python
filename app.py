from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import os

# --- Configuración del Servidor ---
app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

# --- Definición de la Lógica de la Pila ---
class Stack:
    def __init__(self, max_size=6):
        self.items = []
        self.max_size = max_size

    def push(self, item):
        if self.is_full():
            raise ValueError("DESBORDAMIENTO (OVERFLOW): La Pila está llena.")
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            raise ValueError("SUBDESBORDAMIENTO (UNDERFLOW): La Pila está vacía.")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise ValueError("INFO: La Pila está vacía, no hay tope que ver.")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        return len(self.items) >= self.max_size
    
    def get_state(self):
        return self.items

# --- Creación de nuestra Pila "Global" ---
stack = Stack(max_size=6)

# --- Rutas de la API (Sin cambios) ---

@app.route('/push', methods=['POST'])
def push_item():
    try:
        data = request.get_json()
        item = data.get('item')
        if not item:
            return jsonify({"error": "No se proporcionó ningún 'item'"}), 400
        
        stack.push(item)
        
        return jsonify({
            "message": f"Elemento '{item}' apilado.",
            "stack": stack.get_state()
        })
    except ValueError as e:
        return jsonify({
            "error": str(e),
            "stack": stack.get_state()
        }), 400

@app.route('/pop', methods=['POST'])
def pop_item():
    try:
        item = stack.pop()
        return jsonify({
            "message": f"Elemento '{item}' desapilado.",
            "stack": stack.get_state()
        })
    except ValueError as e:
        return jsonify({"error": str(e), "stack": stack.get_state()}), 400

@app.route('/peek', methods=['GET'])
def peek_item():
    try:
        item = stack.peek()
        return jsonify({
            "message": f"El tope es '{item}'.",
            "top_item": item,
            "stack": stack.get_state()
        })
    except ValueError as e:
        return jsonify({"error": str(e), "stack": stack.get_state()}), 400

@app.route('/state', methods=['GET'])
def get_state():
    return jsonify({"stack": stack.get_state()})

# --- ¡NUEVA RUTA PARA SERVIR EL HTML! ---
@app.route('/')
def serve_index():
    # Sirve el archivo 'index.html' desde la misma carpeta
    return send_from_directory('.', 'index.html')

# --- Iniciar el Servidor ---
if __name__ == '__main__':
    # Usamos '0.0.0.0' para que sea accesible externamente (requerido por Render)
    # El puerto es manejado por Render, pero 5000 es un buen default
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)