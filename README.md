# API de Mensajes — Clean Architecture (FastAPI)

# Descripción

Esta API permite *crear y listar mensajes* con información adicional (*metadata*) generada automáticamente, como el número de palabras y caracteres.  
Implementa una *arquitectura limpia (Clean Architecture)* separando las capas de:
- Controlador (FastAPI / Endpoints)
- Servicios (Casos de uso)
- Repositorios (Persistencia)
- Entidades (Modelos de dominio)

# Características principales

- Crear mensajes (`POST /messages/`)
- Listar todos los mensajes (`GET /messages/`)
- Listar mensajes por sesión (`GET /api/messages/{session_id}`)
- Filtrar por remitente (`sender=user|system`)
- Paginación (`limit` y `offset`)
- Base de datos SQLite
- Documentación automática con Swagger UI

---

# Estructura del proyecto

```
app/
│
├── main.py                     # Controlador principal (FastAPI)
├── database.py                 # Configuración de la base de datos
│
├── entities/
│   └── message_entity.py       # Entidad de dominio Message
│
├── model/
│   └── message_model.py        # Modelo ORM SQLAlchemy
│
├── repositories/
│   ├── interface.py            # Interfaz del repositorio
│   └── message_repository.py   # Implementación del repositorio
│
├── use_cases/
│   └── message_service.py      # Lógica de negocio (servicios)
│
├── schemas/
│   └── message_schemas.py      # Esquemas de entrada/salida (Pydantic)
│
├── response/
│   └── message_response.py     # Esquemas de respuesta personalizados
│
├── utils/
│   └── utils.py                # Funciones auxiliares (procesamiento)
│
└── tests/
    ├── conftest.py             # Configuración pytest
    └── test_messages_by_session.py # Pruebas unitarias
```

---

# Configuración del entorno

# Clonar el repositorio
```bash
git clone https://github.com/usuario/mi_api_mensajes.git
cd mi_api_mensajes
```

# Crear entorno virtual e instalar dependencias
```bash
python -m venv venv
source venv/bin/activate   # En Linux/Mac
venv\Scripts\activate      # En Windows

pip install -r requirements.txt
```

# Ejecutar la API
```bash
uvicorn app.main:app --reload
```

Por defecto se ejecuta en:  
[http://127.0.0.1:8000]

---

# Documentación interactiva (Swagger / ReDoc)

FastAPI genera automáticamente dos vistas de documentación:

- **Swagger UI:**  
  [http://127.0.0.1:8000/docs]

-  **ReDoc:**  
  [http://127.0.0.1:8000/redoc]

Desde allí puedes **probar los endpoints** sin usar Postman.

---

# Endpoints principales

# Crear mensaje
**POST /messages/**  
Crea un nuevo mensaje y genera metadata automáticamente.

# Request
```json
{
  "session_id": "session-abcdef",
  "content": "Hola, ¿cómo puedo ayudarte hoy?",
  "sender": "system"
}
```

# Response
```json
{
  "status": "success",
  "data": {
    "message_id": "msg-123456",
    "session_id": "session-abcdef",
    "content": "Hola, ¿cómo puedo ayudarte hoy?",
    "timestamp": "2025-10-26T14:30:00Z",
    "sender": "system",
    "metadata": {
      "word_count": 6,
      "character_count": 32,
      "processed_at": "2025-10-26T14:30:01Z"
    }
  }
}
```

---

# Listar todos los mensajes
**GET /messages/**  
Devuelve la lista completa de mensajes registrados.

---

# Obtener mensajes por sesión
**GET /api/messages/{session_id}**

Permite filtrar por:
- **sender** → `"user"` o `"system"`
- **limit** → número de registros a devolver
- **offset** → desplazamiento para paginación

# Ejemplo
```
GET /api/messages/session-abcdef?sender=user&limit=2&offset=0
```

# Response
```json
[
  {
    "status": "success",
    "data": {
      "message_id": "msg-789",
      "session_id": "session-abcdef",
      "content": "Hola, soy el usuario.",
      "timestamp": "2025-10-26T10:00:00Z",
      "sender": "user",
      "metadata": {
        "word_count": 4,
        "character_count": 20,
        "processed_at": "2025-10-26T10:00:01Z"
      }
    }
  }
]
```

---

# Ejecución de pruebas

Ejecuta:
```bash
pytest -v
```

Para ver salida detallada:
```bash
pytest -s -v
```

Las pruebas verifican:
- Creación de mensajes (`POST /messages/`)
- Filtrado y paginación (`GET /api/messages/{session_id}`)
- Respuestas esperadas y códigos HTTP

---

# Dependencias principales (`requirements.txt`)
```
annotated-doc==0.0.3
annotated-types==0.7.0
anyio==4.11.0
click==8.3.0
colorama==0.4.6
fastapi==0.120.0
greenlet==3.2.4
h11==0.16.0
idna==3.11
pydantic==2.12.3
pydantic_core==2.41.4
sniffio==1.3.1
SQLAlchemy==2.0.44
starlette==0.48.0
typing-inspection==0.4.2
typing_extensions==4.15.0
uvicorn==0.38.0
pytest
pytest-cov
requests
httpx
```

---

# Autor

Desarrollado por **Felipe Andrade**  
Proyecto educativo — Arquitectura Limpia con FastAPI
