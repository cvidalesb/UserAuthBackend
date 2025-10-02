# UserAuth - Sistema de Autenticación con Firebase

Un sistema de autenticación web completo que utiliza Firebase para la autenticación de usuarios y FastAPI como backend, con una interfaz web moderna para el manejo de formularios.

## 🚀 Características

- **Autenticación con Firebase**: Integración completa con Firebase Authentication
- **API REST**: Backend desarrollado con FastAPI
- **Base de datos**: SQLAlchemy con soporte para SQLite y PostgreSQL
- **Frontend moderno**: Interfaz web responsiva con HTML, CSS y JavaScript
- **Dockerizado**: Configuración lista para contenedores
- **Gestión de formularios**: Sistema para crear y consultar formularios por usuario

## 🛠️ Tecnologías

### Backend
- **FastAPI**: Framework web moderno y rápido para APIs
- **Firebase Admin SDK**: Autenticación y autorización
- **SQLAlchemy**: ORM para manejo de base de datos
- **Pydantic**: Validación de datos
- **Uvicorn**: Servidor ASGI

### Frontend
- **HTML5**: Estructura semántica
- **CSS3**: Estilos modernos y responsivos
- **JavaScript**: Lógica del cliente
- **Firebase SDK**: Autenticación en el frontend

### Base de Datos
- **SQLite**: Base de datos por defecto (desarrollo)
- **PostgreSQL**: Soporte para producción

## 📋 Requisitos Previos

- Python 3.11+
- Node.js (para desarrollo frontend)
- Cuenta de Firebase con proyecto configurado
- Docker (opcional)

## ⚙️ Instalación

### 1. Clonar el repositorio

```bash
git clone <repository-url>
cd UserAuth
```

### 2. Configurar entorno virtual

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar Firebase

1. Descarga el archivo de credenciales de Firebase (`firebase-service-account.json`) desde la consola de Firebase
2. Colócalo en la raíz del proyecto
3. O configura la variable de entorno `FIREBASE_CREDENTIALS` con el contenido JSON

### 5. Configurar variables de entorno (opcional)

Crea un archivo `.env` en la raíz del proyecto:

```env
DATABASE_URL=sqlite:///./test.db
FIREBASE_CREDENTIALS={"type":"service_account",...}
```

## 🚀 Uso

### Desarrollo local

```bash
uvicorn main:app --reload
```

La aplicación estará disponible en `http://localhost:8000`

### Con Docker

```bash
docker build -t userauth .
docker run -p 8000:8000 userauth
```

## 📁 Estructura del Proyecto

```
UserAuth/
├── app/                    # Código del backend
│   ├── __init__.py
│   ├── auth.py            # Lógica de autenticación Firebase
│   ├── database.py        # Configuración de base de datos
│   ├── models.py          # Modelos SQLAlchemy
│   ├── routes.py          # Endpoints de la API
│   └── schemas.py         # Esquemas Pydantic
├── frontend/              # Código del frontend
│   ├── index.html         # Página principal
│   ├── login.html         # Página de login
│   ├── dashboard.html     # Dashboard de usuario
│   ├── styles.css         # Estilos CSS
│   └── app.js            # Lógica JavaScript
├── main.py               # Punto de entrada de la aplicación
├── requirements.txt      # Dependencias de Python
├── Dockerfile           # Configuración de Docker
└── README.md           # Este archivo
```

## 🔌 API Endpoints

### Autenticación
Todos los endpoints requieren un token Bearer de Firebase en el header `Authorization`.

### Endpoints disponibles

- `GET /api/health` - Verificar estado de la API
- `POST /api/submit-form` - Enviar formulario (requiere autenticación)
- `GET /api/my-data` - Obtener datos del usuario (requiere autenticación)

### Ejemplo de uso de la API

```bash
# Enviar formulario
curl -X POST "http://localhost:8000/api/submit-form" \
  -H "Authorization: Bearer YOUR_FIREBASE_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"nombre": "Juan Pérez", "mensaje": "Hola mundo"}'

# Obtener mis datos
curl -X GET "http://localhost:8000/api/my-data" \
  -H "Authorization: Bearer YOUR_FIREBASE_TOKEN"
```

## 🎨 Frontend

El frontend incluye:

- **Página de inicio** (`/`): Bienvenida y enlace al login
- **Login** (`/login.html`): Autenticación con Firebase
- **Dashboard** (`/dashboard.html`): Panel de usuario autenticado

### Configuración del Frontend

Para configurar Firebase en el frontend, actualiza la configuración en `frontend/app.js`:

```javascript
const firebaseConfig = {
  apiKey: "your-api-key",
  authDomain: "your-project.firebaseapp.com",
  projectId: "your-project-id",
  // ... más configuración
};
```

## 🗄️ Base de Datos

### Modelo de datos

**Formulario**
- `id`: Identificador único (Integer, Primary Key)
- `user_id`: ID del usuario de Firebase (String, Index)
- `nombre`: Nombre del formulario (String)
- `mensaje`: Contenido del mensaje (String)

### Migraciones

Las tablas se crean automáticamente al iniciar la aplicación. Para bases de datos en producción, considera usar Alembic para migraciones.

## 🐳 Docker

### Construir imagen

```bash
docker build -t userauth .
```

### Ejecutar contenedor

```bash
docker run -p 8000:8000 \
  -e DATABASE_URL=postgresql://user:pass@host:port/db \
  -e FIREBASE_CREDENTIALS='{"type":"service_account",...}' \
  userauth
```

## 🔧 Configuración de Producción

### Variables de entorno recomendadas

```env
DATABASE_URL=postgresql://username:password@localhost/dbname
FIREBASE_CREDENTIALS={"type":"service_account",...}
```

### Consideraciones de seguridad

- Nunca commites el archivo `firebase-service-account.json`
- Usa variables de entorno para credenciales sensibles
- Configura HTTPS en producción
- Implementa rate limiting para los endpoints

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 📞 Soporte

Si tienes preguntas o necesitas ayuda, por favor abre un issue en el repositorio.

## 🔄 Changelog

### v1.0.0
- Implementación inicial
- Autenticación con Firebase
- API REST con FastAPI
- Frontend básico
- Soporte para Docker
