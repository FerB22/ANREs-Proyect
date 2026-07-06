# Proyecto ANREs - Gestor de Personajes

Una aplicación web desarrollada con Flask y SQLite para gestionar el extenso catálogo de personajes del universo ANRE. Este sistema proporciona una interfaz intuitiva para registrar, explorar y administrar perfiles detallados, asegurando que cada idea, por más compleja o elaborada que sea, tenga un espacio estructurado.

## 🚀 Características Principales

- **Gestión completa (CRUD):** creación, lectura, actualización y eliminación de perfiles de personajes.
- **Búsqueda y filtrado avanzado:** permite filtrar personajes por nombre, alias, ocupación, división, estado operativo o por una lista fija de 88 países de origen.
- **Paginación inteligente:** navegación eficiente del catálogo, configurada para mostrar 12 personajes por página.
- **Perfiles profundos:** la base de datos está diseñada para abarcar múltiples dimensiones de cada personaje:
  - Datos tácticos: nombre clave, alias operativo, división, rol táctico e intervención tecnológica.
  - Datos personales: nombre civil, país de origen, idioma y ocupación.
  - Perfil psicológico y lore: descripción breve, rasgos de personalidad, historia resumida, pasado urgente y perfil de resiliencia.
  - Relaciones clave: dinámicas y conexiones con el Director y Reva.
- **Despliegue rápido:** utiliza SQLite (`anre.db`), lo que permite que la base de datos se inicialice automáticamente sin configuraciones complejas.

## 🛠️ Tecnologías utilizadas

- **Backend:** Python 3, Flask.
- **Base de datos:** SQLite3 mediante la librería estándar `sqlite3`.
- **Frontend:** HTML5, CSS, JavaScript y Jinja2.
- **Gestión de entorno:** `python-dotenv` para la protección de variables sensibles.

## 📋 Requisitos previos

Asegúrate de tener instalado [Python 3.x](https://www.python.org/downloads/) en tu entorno de desarrollo.

## ⚙️ Instalación y configuración

1. **Clona o descarga el proyecto** y abre una terminal en la carpeta raíz del repositorio.
2. **Crea un entorno virtual** para mantener las dependencias aisladas:

   ```bash
   python -m venv venv
   ```

3. **Activa el entorno virtual**:

   - En Windows:

     ```bash
     venv\Scripts\activate
     ```

   - En Linux o macOS:

     ```bash
     source venv/bin/activate
     ```

4. **Instala las dependencias necesarias**:

   ```bash
   pip install flask python-dotenv
   ```

5. **Ejecuta la aplicación**:

   ```bash
   python app.py
   ```

6. **Abre el navegador** y entra a la dirección que te muestre Flask, normalmente:

   ```bash
   http://127.0.0.1:5000
   ```

## 📁 Estructura general

- `app.py`: aplicación principal de Flask.
- `models.py`: lógica de base de datos y operaciones CRUD.
- `templates/`: plantillas HTML de la interfaz.
- `static/`: estilos, scripts e imágenes.
- `generar_fichas_anre.py`: generador de fichas de personajes.
- `anre.db`: base de datos SQLite generada automáticamente.

## 🧩 Uso del sistema

- Usa la página principal para acceder al listado de personajes.
- Aplica filtros por división, estado y país para encontrar perfiles más rápido.
- Crea, edita o elimina personajes desde las tarjetas o las vistas de detalle.
- Si generas fichas con `generar_fichas_anre.py`, luego puedes cargarlas o adaptarlas al sistema web.

## Nota final

Este proyecto combina una base técnica simple con un universo narrativo amplio, así que conviene mantener consistencia entre el generador de fichas, la base de datos y las vistas web para evitar desajustes en los filtros o campos visibles. [file:1][file:3][file:4]