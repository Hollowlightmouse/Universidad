from flask import Flask, render_template_string, request, redirect
import redis
import uuid
import json
from datetime import datetime

app = Flask(__name__)

# Conexión a Redis
db = redis.Redis(host='localhost', port=6379, decode_responses=True)

# Plantilla HTML para gestión de inventario
HTML_FORM = '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <title>Gestión de Inventario - Redis</title>
    <!-- Bootstrap CDN para estilo rápido -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Google Fonts para tipografía interesante -->
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary-color: #f39c12;
            --secondary-color: #e8f4f8;
            --text-dark: #2c3e50;
            --border-radius: 12px;
            --shadow: 0 2px 8px rgba(0,0,0,0.08);
        }
        
        * { font-family: 'Poppins', sans-serif; }
        
        body {
            background: linear-gradient(135deg, #fffacd 0%, #fff8dc 100%);
            color: var(--text-dark);
            min-height: 100vh;
        }
        
        .container { max-width: 1200px; }
        
        header h1 {
            font-weight: 600;
            margin-bottom: 2rem;
            color: var(--text-dark);
        }
        
        .form-section {
            background: white;
            border-radius: var(--border-radius);
            box-shadow: var(--shadow);
            padding: 2rem;
            margin-bottom: 2.5rem;
        }
        
        .form-section h2 {
            font-size: 1.3rem;
            font-weight: 600;
            margin-bottom: 1.5rem;
            color: var(--text-dark);
        }
        
        .form-control, .form-label {
            border-radius: var(--border-radius);
        }
        
        .form-control {
            border: 1px solid #e0e0e0;
            box-shadow: none;
        }
        
        .form-control:focus {
            border-color: var(--primary-color);
            box-shadow: 0 0 0 0.2rem rgba(243, 156, 18, 0.15);
        }
        
        .btn-submit {
            background: var(--primary-color);
            border: none;
            border-radius: var(--border-radius);
            padding: 0.6rem 1.5rem;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        
        .btn-submit:hover {
            background: #e67e22;
            transform: translateY(-2px);
        }
        
        .inventario { margin-top: 3rem; }
        
        .inventario h2 {
            font-size: 1.3rem;
            font-weight: 600;
            margin-bottom: 1.5rem;
            color: var(--text-dark);
        }
        
        .producto-item {
            background: white;
            border-radius: var(--border-radius);
            box-shadow: var(--shadow);
            overflow: hidden;
            transition: all 0.3s ease;
        }
        
        .producto-item:hover {
            box-shadow: 0 6px 16px rgba(0,0,0,0.12);
            transform: translateY(-4px);
        }
        
        .producto-header {
            background: linear-gradient(135deg, var(--primary-color) 0%, #f4a030 100%);
            padding: 1rem;
            color: white;
        }
        
        .producto-header h5 {
            margin: 0;
            font-weight: 600;
            font-size: 1.1rem;
        }
        
        .producto-body {
            padding: 1.5rem;
        }
        
        .producto-body p {
            margin: 0.5rem 0;
            font-size: 0.95rem;
            line-height: 1.5;
        }
        
        .producto-footer {
            background: var(--secondary-color);
            padding: 1rem;
            font-size: 0.85rem;
            color: #666;
            border-top: 1px solid #e0e0e0;
        }
        
        .empty-state {
            text-align: center;
            padding: 3rem 1rem;
            color: #888;
        }
    </style>
</head>
<body>
    <div class="container py-5">
        <!-- Header -->
        <header class="text-center">
            <h1>📦 Gestión de Inventario</h1>
        </header>
        
        <!-- Formulario -->
        <div class="form-section">
            <h2>Nuevo Producto</h2>
            <form method="POST" action="/agregar-producto">
                <div class="row">
                    <div class="col-md-6 mb-3">
                        <label class="form-label">Nombre</label>
                        <input type="text" class="form-control" name="nombre" required>
                    </div>
                    <div class="col-md-3 mb-3">
                        <label class="form-label">Cantidad</label>
                        <input type="number" class="form-control" name="cantidad" min="1" required>
                    </div>
                    <div class="col-md-3 mb-3">
                        <label class="form-label">Precio</label>
                        <input type="number" class="form-control" name="precio" step="0.01" min="0" required>
                    </div>
                    <div class="col-12 mb-3">
                        <label class="form-label">Descripción</label>
                        <textarea class="form-control" name="descripcion" rows="2"></textarea>
                    </div>
                    <div class="col-12">
                        <button type="submit" class="btn btn-submit">Guardar</button>
                    </div>
                </div>
            </form>
        </div>
        
        <!-- Inventario -->
        <div class="inventario">
            <h2>Inventario</h2>
            {% if productos %}
                <div class="row g-3">
                {% for producto in productos %}
                    <div class="col-lg-4 col-md-6">
                        <div class="producto-item">
                            <div class="producto-header">
                                <h5>{{ producto.nombre }}</h5>
                            </div>
                            <div class="producto-body">
                                <p><strong>Cantidad:</strong> {{ producto.cantidad }} un.</p>
                                <p><strong>Precio:</strong> ${{ "%.2f"|format(producto.precio|float) }}</p>
                                <p>{{ producto.descripcion }}</p>
                            </div>
                            <div class="producto-footer">
                                <div><strong>ID:</strong> {{ producto.id }}</div>
                                <div><strong>Registro:</strong> {{ producto.fecha }}</div>
                            </div>
                        </div>
                    </div>
                {% endfor %}
                </div>
            {% else %}
                <div class="empty-state">
                    <p>Sin productos registrados</p>
                </div>
            {% endif %}
        </div>
    </div>
    <!-- scripts bootstrap (opcional para componentes interactivos) -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
'''

@app.route('/')
def index():
    """Muestra la página principal con el formulario y lista de productos"""
    keys = db.keys('producto:*')
    productos = []
    
    for key in keys:
        producto_json = db.get(key)
        if producto_json:
            producto = json.loads(producto_json)
            producto['id'] = key.split(':')[1]
            productos.append(producto)
    
    return render_template_string(HTML_FORM, productos=productos)

@app.route('/agregar-producto', methods=['POST'])
def agregar_producto():
    """Recibe datos del formulario y los guarda en Redis"""
    try:
        nombre = request.form.get('nombre', '').strip()
        cantidad = request.form.get('cantidad', '0')
        precio = request.form.get('precio', '0')
        descripcion = request.form.get('descripcion', '').strip()
        
        if not nombre or not cantidad or not precio:
            return "Error: Faltan datos requeridos", 400
        
        producto_id = str(uuid.uuid4())[:12]
        
        producto_data = {
            "nombre": nombre,
            "cantidad": int(cantidad),
            "precio": float(precio),
            "descripcion": descripcion,
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        db.set(f"producto:{producto_id}", json.dumps(producto_data, ensure_ascii=False))
        
        return redirect('/')
    
    except Exception as e:
        return f"Error al guardar el producto: {str(e)}", 500

if __name__ == '__main__':
    app.run(debug=True)