# 🌤️ Weather Pro App

Aplicación web desarrollada con Python (Flask) que permite consultar el clima de cualquier ciudad del mundo utilizando la API de Open-Meteo.

---

## 🚀 Descripción

Weather Pro es una aplicación web interactiva que:

* Solicita al usuario el nombre de una ciudad
* Verifica si la ciudad existe mediante una API de geocodificación
* Obtiene coordenadas (latitud y longitud)
* Consulta datos meteorológicos
* Muestra:

  * Nombre de la ciudad
  * Coordenadas
  * Temperaturas máximas y mínimas
  * Datos de los últimos 2 días, el día actual y los siguientes 2 días
* Presenta la información en:

  * Tarjetas visuales
  * Gráfica de líneas (temperatura máxima y mínima)

---

## 🧩 Tecnologías utilizadas

* Python 3.x
* Flask (framework web)
* HTML5
* CSS3
* JavaScript (Fetch API)
* Chart.js (visualización de datos)
* Open-Meteo API (Geocoding + Weather)

---

## 📦 Requisitos

Antes de ejecutar la aplicación, asegúrate de tener instalado:

* Python 3.8 o superior
* pip (gestor de paquetes de Python)
* Navegador web moderno (Chrome, Edge, Firefox)

---

## ⚙️ Instalación

### 1. Clonar o descargar el proyecto

```bash
git clone <repo_url>
cd Weather_app
```

O simplemente descarga y descomprime el proyecto.

---

### 2. Crear entorno virtual (recomendado)

```bash
python -m venv venv
```

Activar entorno:

* Windows:

```bash
venv\Scripts\activate
```

* Mac/Linux:

```bash
source venv/bin/activate
```

---

### 3. Instalar dependencias

```bash
pip install flask requests
```

---

## ▶️ Ejecución

Ejecuta la aplicación con:

```bash
python app.py
```

Luego abre tu navegador en:

```
http://127.0.0.1:5000/
```

---

## 📁 Estructura del proyecto

```
Weather_app/
│── app.py
│── templates/
│     └── index.html
│── static/
      └── style.css
```

---

## 🌐 Uso de la aplicación

1. Ingresa el nombre de una ciudad
2. Haz clic en **Buscar**
3. Visualiza:

   * Coordenadas
   * Datos climáticos
   * Gráfica de temperaturas
4. Usa el botón **Limpiar** para reiniciar

---

## ⚠️ Manejo de errores

La aplicación incluye manejo de errores para:

* Ciudad no encontrada
* Fallos en la API
* Problemas de conexión
* Entrada vacía

---

## 🔐 Permisos y API

Esta aplicación utiliza la API pública de **Open-Meteo**, la cual:

* No requiere autenticación
* Es gratuita para uso básico
* No necesita claves API

Más información:
[https://open-meteo.com/](https://open-meteo.com/)

---

## 📜 Licencia

Este proyecto se distribuye bajo la licencia MIT.

Puedes:

* Usar
* Modificar
* Distribuir

Siempre que mantengas la atribución original.

---

## 🚧 Nota de desarrollo

Este proyecto está diseñado con fines educativos y como base para:

* Aplicaciones más complejas
* Dashboards profesionales
* Herramientas de ingeniería

---

## 🔥 Futuras mejoras

* Iconos dinámicos del clima
* Descripción meteorológica
* Integración con bases de datos
* Deploy en la nube
* Integración con herramientas de ingeniería

---

## 👨‍💻 Autor

Desarrollado como parte de un proceso de aprendizaje en:

* Programación con Python
* Desarrollo web
* Uso de IA para generación de código

---

## 💡 Nota final

Este proyecto demuestra cómo es posible construir aplicaciones funcionales en poco tiempo combinando:

* Conocimientos de ingeniería
* Programación
* Inteligencia artificial

---
