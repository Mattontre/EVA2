# Seguridad LTDA — Sistema de Inventario

## 📋 Descripción del proyecto

Sistema web de gestión de inventario desarrollado con **Python y Django**, como parte del proyecto académico de Desarrollo Seguro (DevSecOps).

El objetivo es gestionar productos, controlar las entradas y salidas de bodega y mantener registros de auditoría de las operaciones realizadas.

## 🛠️ Tecnologías utilizadas

- Python
- Django
- HTML
- CSS
- SQLite
- Git y GitHub

## ✅ Funcionalidades implementadas

### Gestión de productos

- Listar productos.
- Crear productos.
- Editar productos.
- Eliminar productos.
- Validar los datos ingresados.
- Gestionar código, nombre, código de barras, grupo, subgrupo, ficha técnica, unidad de medida, cantidad y precio.

### Movimientos de bodega

- Registrar entradas de productos.
- Registrar salidas de productos.
- Actualizar automáticamente el stock.
- Evitar salidas superiores al stock disponible.
- Consultar el historial de movimientos.

### Seguridad y auditoría

- Inicio y cierre de sesión.
- Restricción de operaciones administrativas mediante grupos de usuarios.
- Registro de acciones sobre productos.
- Registro de movimientos de bodega.
- Almacenamiento de usuario, acción, detalle y fecha en los registros de auditoría.

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

Abre una terminal y ejecuta:

```bash
git clone https://github.com/Mattontre/EVA2.git
cd EVA2
```

### 2. Crear un entorno virtual

En Windows, ejecuta:

```powershell
python -m venv .venv
```

Activa el entorno virtual con PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Si utilizas CMD en lugar de PowerShell:

```cmd
.venv\Scripts\activate.bat
```

### 3. Instalar las dependencias

El proyecto incluye el archivo `requirements.txt`, que contiene las dependencias necesarias.

Ejecuta:

```bash
python -m pip install -r requirements.txt
```

### 4. Configurar Supabase (opcional)

En Supabase, abre **Connect** y copia la URI de PostgreSQL (usa **Session pooler** si tu red no permite conexiones directas). En la raíz del proyecto, crea o edita `.env`:

```dotenv
DATABASE_URL=<pega-aqui-la-uri-de-postgresql-de-supabase>
DJANGO_SECRET_KEY=<una-clave-secreta-aleatoria>
```

No compartas ni subas `.env` al repositorio. La configuración usa Supabase cuando existe `DATABASE_URL`; si no, Django continúa usando SQLite local.

### 5. Crear la base de datos

Ejecuta las migraciones:

```bash
python manage.py migrate
```

### 6. Crear un usuario administrador

```bash
python manage.py createsuperuser
```

Django solicitará un nombre de usuario y una contraseña. Introduce las credenciales que quieras utilizar.

**Importante:** no se garantiza que exista una cuenta con usuario `admin` y contraseña `admin`. Cada integrante debe crear su propia cuenta si no existe una previamente configurada.

### 7. Iniciar el servidor

```bash
python manage.py runserver
```

Abre el sistema en el navegador:

- Aplicación: http://127.0.0.1:8000/
- Inicio de sesión: http://127.0.0.1:8000/login/
- Panel de administración: http://127.0.0.1:8000/admin/

## 🔑 Usuarios y permisos

### Administrador de Django

Para acceder al panel `/admin/`, utiliza el usuario y la contraseña creados mediante `createsuperuser`.

### Administrador de inventario

Para crear, editar o eliminar productos y registrar movimientos de bodega, el usuario debe pertenecer al grupo:

`AdministradoresInventario`

Para configurar este permiso:

1. Inicia sesión en el panel de administración de Django.
2. Entra en **Grupos**.
3. Crea el grupo `AdministradoresInventario` si todavía no existe.
4. Entra en **Usuarios**.
5. Selecciona el usuario autorizado y agrégalo al grupo.

El acceso al panel de administración y los permisos para gestionar el inventario son configuraciones independientes.

## 📦 Estructura del proyecto

```text
EVA2/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── inventario/
│   ├── migrations/
│   ├── static/
│   │   └── inventario/
│   │       └── estilos.css
│   ├── templates/
│   │   └── inventario/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## 🧪 Comprobar el funcionamiento

Para verificar la configuración de Django:

```bash
python manage.py check
```

Para ejecutar las pruebas automatizadas:

```bash
python manage.py test
```

Las pruebas deben revisarse y ampliarse a medida que se incorporen nuevas funcionalidades.

## 🔒 Buenas prácticas de seguridad

- No subir contraseñas, tokens ni claves privadas a GitHub.
- No subir archivos `.env` con información sensible.
- No subir la carpeta `.venv`.
- No subir la base de datos local `db.sqlite3`.
- Validar los datos recibidos en los formularios.
- Mantener protegidas las vistas que requieren permisos administrativos.
- Revisar los cambios antes de incorporarlos a la rama principal.
- No utilizar contraseñas débiles en entornos compartidos o de producción.

## 🤝 Trabajo en equipo con Git y GitHub

El equipo trabaja directamente sobre la rama `main` del repositorio.

Para subir cambios a GitHub, ejecutar:

```bash
git add .
git commit -m "Descripción de los cambios"
git push origin main
```

Si otro integrante ha subido cambios al repositorio, se recomienda ejecutar `git pull origin main` antes de continuar trabajando para mantener el proyecto actualizado y evitar conflictos.

**Importante:** coordinar los cambios entre los integrantes para evitar modificar los mismos archivos simultáneamente.

## 📌 Tareas pendientes

- Ampliar las pruebas automatizadas.
- Verificar los permisos y las validaciones de seguridad.
- Configurar SonarQube y SonarScanner.
- Analizar el código y corregir los problemas detectados.
- Documentar los resultados de las pruebas.
- Preparar evidencias para la evaluación de Desarrollo Seguro (DevSecOps).

## 👥 Integrantes del equipo

- **Jeremy Rincón**
- **Matías Parraz**
- **Benjamin Gutiérrez**

## 📚 Información académica

**Proyecto:** ERP Seguridad LTDA — Módulo de Inventario  
**Asignatura:** Desarrollo Seguro (DevSecOps)  
**Repositorio GitHub:** https://github.com/Mattontre/EVA2