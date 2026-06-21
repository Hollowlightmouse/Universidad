# 📖 Guía Explicativa: Sistema de Gestión de Inventario con Redis

Una guía completa para entender cómo funciona esta aplicación, incluso si no tienes experiencia en programación.

---

## 1️⃣ ¿Qué es esta aplicación?

Es un **sistema de control de inventario** que funciona en tu navegador web. Permite:
- ✅ Agregar productos (nombre, cantidad, precio, descripción)
- ✅ Ver todos los productos registrados
- ✅ Guardar información en una base de datos llamada **Redis**

---

## 2️⃣ ¿Qué es Redis?

**Redis** es como un archivo especial muy rápido que guarda información en la memoria de tu computadora. 

**Comparación simple:**
- Archivo normal: Información guardada lentamente en el disco
- **Redis**: Información guardada muy rápido en la memoria RAM

En esta aplicación, Redis actúa como el "almacén" donde se guardan todos los productos.

---

## 3️⃣ Estructura del código

### **A. Las Importaciones (líneas 1-5)**

```python
from flask import Flask, render_template_string, request, redirect
import redis
import uuid
import json
from datetime import datetime
```

Imagina que son las "herramientas" que vamos a usar:

| Herramienta | ¿Qué hace? |
|-------------|-----------|
| **Flask** | Crea el servidor web (lo que ves en el navegador) |
| **redis** | Conecta con la base de datos Redis |
| **uuid** | Genera IDs únicos automáticamente |
| **json** | Convierte datos a un formato que Redis entiende |
| **datetime** | Obtiene la fecha y hora actual |

---

### **B. Configuración Inicial (líneas 7-10)**

```python
app = Flask(__name__)
db = redis.Redis(host='localhost', port=6379, decode_responses=True)
```

**¿Qué pasa aquí?**
- Se **crea la aplicación** web (Flask)
- Se **conecta con Redis** en tu computadora local (puerto 6379)

---

### **C. El HTML (líneas 12-216)**

Es todo lo visual que ves en el navegador:
- Colores amarillos suaves
- Formulario para agregar productos
- Tarjetas que muestran los productos

**Las partes principales:**

| Sección | Descripción |
|---------|-------------|
| **Header** | Título "📦 Gestión de Inventario" |
| **Formulario** | Campos para llenar: Nombre, Cantidad, Precio, Descripción |
| **Inventario** | Muestra todos los productos guardados en forma de tarjetas |

---

### **D. La Función `index()` (líneas 219-232)**

```python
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
```

**¿Qué hace esta función?**

1. **`@app.route('/')`**: Define que cuando entres a `http://127.0.0.1:5000/` se ejecute esta función
2. **`db.keys('producto:*')`**: Busca TODAS las claves en Redis que empiezan con "producto:"
3. **Bucle `for`**: Recorre cada producto
4. **`json.loads()`**: Convierte el JSON guardado en Redis a diccionario Python (información legible)
5. **Retorna**: HTML renderizado con la lista de productos

**Analogía:**
- Redis almacena datos como cajas etiquetadas
- Esta función abre todas las cajas, verifica su contenido, y lo pasa al HTML

---

### **E. La Función `agregar_producto()` (líneas 234-262)**

```python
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
```

**¿Qué hace paso a paso?**

| Paso | Descripción |
|------|-------------|
| 1 | Obtiene datos del formulario (nombre, cantidad, precio, descripción) |
| 2 | Valida que NO falten datos importantes |
| 3 | Genera un ID único automático usando `uuid.uuid4()` |
| 4 | Crea un diccionario con toda la información del producto |
| 5 | Añade la fecha/hora actual automáticamente |
| 6 | Guarda TODO en Redis como JSON |
| 7 | Redirige a la página principal para ver el producto guardado |
| 8 | Si hay error, lo captura y muestra el mensaje |

---

## 4️⃣ El Flujo Completo (paso a paso)

### **Escenario: Usuario agrega un producto**

1. **Usuario abre navegador**
   - Entra a `http://127.0.0.1:5000`
   - Se ejecuta `index()`
   - Ve el formulario vacío (sin productos aún)

2. **Usuario llena el formulario**
   - Nombre: "Laptop"
   - Cantidad: 5
   - Precio: 1200.50
   - Descripción: "Dell Inspiron 15"

3. **Usuario hace click en "Guardar"**
   - Se ejecuta `agregar_producto()`
   - Se validan los datos
   - Se genera ID único (ej: "a1b2c3d4e5f6")
   - Se crea diccionario con toda la info + fecha
   - Se convierte a JSON: `{"nombre": "Laptop", "cantidad": 5, ...}`
   - Se guarda en Redis con clave: `producto:a1b2c3d4e5f6`

4. **Se redirige a la página principal**
   - Se ejecuta `index()` automáticamente
   - Busca todas las claves "producto:*" en Redis
   - Encuentra el producto nuevo
   - Lo muestra en una tarjeta bonita en el HTML

---

## 5️⃣ Estructura de Datos en Redis

Cuando guardas un producto, Redis almacena algo así:

```
Clave: producto:a1b2c3d4e5f6
Valor: {"nombre": "Laptop", "cantidad": 5, "precio": 1200.5, "descripcion": "Dell Inspiron 15", "fecha": "2026-03-05 14:30:22"}
```

**Datos guardados:**
- Nombre del producto
- Cantidad en inventario
- Precio unitario
- Descripción
- Fecha de registro automática

---

## 6️⃣ Cómo Ejecutar la Aplicación

### **Windows (PowerShell):**
```powershell
cd C:\Users\User\Downloads\Redis
python prueba.py
```

### **Qué ves en la pantalla:**
```
 * Serving Flask app 'prueba'
 * Running on http://127.0.0.1:5000
```

### **Abre el navegador:**
- Dirección: `http://127.0.0.1:5000`
- ¡Listo! Aparece la aplicación

---

## 7️⃣ Conceptos Clave Explicados

### **Flask**
Es un "marco de trabajo" que facilita crear aplicaciones web. Sin Flask tendrías que escribir mucho más código.

### **Rutas (@app.route)**
Son las direcciones web:
- `/` → Página principal (mostrar productos)
- `/agregar-producto` → Recibir datos del formulario

### **POST vs GET**
- **GET**: Obtener información (por defecto)
- **POST**: Enviar información segura (formularios)

### **JSON**
Formato estándar para guardar información de forma estructurada. Ejemplo:
```json
{
  "nombre": "Laptop",
  "cantidad": 5,
  "precio": 1200.50
}
```

### **UUID**
Identificador único. Es casi imposible que dos se repitan.
Ejemplo: `550e8400-e29b-41d4-a716-446655440000`

---

## 8️⃣ Resumen Visual

```
┌─────────────────────────────────────────────────┐
│              Navegador (HTML)                   │
│  ┌──────────────────────────────┐               │
│  │  Formulario                  │               │
│  │  [ Nombre ]                  │               │
│  │  [ Cantidad ]                │               │
│  │  [ Precio ]                  │               │
│  │  [ Descripción ]             │               │
│  │  [Guardar]                   │               │
│  └──────────────────────────────┘               │
│                ↓                                 │
│          Cuando hace click                       │
└─────────────────────────────────────────────────┘
                 ↓
         ┌──────────────┐
         │ Flask        │
         │ (Servidor)   │
         └──────────────┘
                 ↓
     agregar_producto()
                 ↓
         ┌──────────────┐
         │ Redis        │
         │ (Base Datos) │
         └──────────────┘
                 ↓
    Guarda: producto:xyz123
             {"nombre": "...", ...}
                 ↓
         Redirige a /
                 ↓
         index() lee todo
                 ↓
    Muestra en HTML → Navegador
```

---

## 9️⃣ Preguntas Frecuentes

**P: ¿Qué pasa si no tengo Redis instalado?**
R: Verás un error de conexión. Necesitas tener Redis corriendo (en Docker o instalado localmente).

**P: ¿Dónde se guardan los datos cuando cierro la aplicación?**
R: En Redis (memoria). Si Redis se apaga, los datos se pierden (depende de tu configuración).

**P: ¿Puedo cambiar los colores del sitio?**
R: Sí, en la sección `<style>` del HTML, modifica las variables CSS (colores, bordes, sombras).

**P: ¿Qué es Puerto 6379?**
R: Es donde escucha Redis. Es como una "puerta" específica del servidor.

---

## 🔟 Conclusión

Esta aplicación es un **ejemplo práctico** de:
- ✅ Frontend (HTML en el navegador)
- ✅ Backend (Python/Flask en el servidor)
- ✅ Base de datos (Redis)

Todos trabajan juntos para permitirte guardar y ver productos de forma rápida y elegante. 🚀

---

**Autor:** Sistema de Gestión de Inventario  
**Fecha:** 2026-03-05  
**Tecnología:** Flask + Redis + HTML/CSS
