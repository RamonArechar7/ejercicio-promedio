# Ejercicio 1 – API de Promedio de Calificaciones

## Descripción
API REST desarrollada con Flask que calcula el promedio de calificaciones de un estudiante.

## Requisitos
- Python 3.8 o superior
- Flask

## Instalación

### 1. Crear entorno virtual
```bash
python -m venv venv
```

### 2. Activar entorno virtual

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / Mac:**
```bash
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

## Ejecución
```bash
python app.py
```
El servidor correrá en: `http://127.0.0.1:5000`

---

## Endpoint disponible

### POST `/promedio`

Calcula el promedio de una lista de calificaciones.

**Body (JSON):**
```json
{
  "nombre": "Juan",
  "calificaciones": [80, 90, 85, 70]
}
```

**Respuesta exitosa (200):**
```json
{
  "nombre": "Juan",
  "calificaciones": [80, 90, 85, 70],
  "total_calificaciones": 4,
  "promedio": 81.25
}
```

**Errores posibles:**
- `400` – Faltan campos requeridos o datos inválidos.

---

## Prueba con Postman

1. Método: `POST`
2. URL: `http://127.0.0.1:5000/promedio`
3. Body → raw → JSON:
```json
{
  "nombre": "Juan",
  "calificaciones": [80, 90, 85, 70]
}
```
![Prueba POST](img/post.png)

![Prueba GET](img/get.png)
