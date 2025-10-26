import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db
from app.main import app

# Base de datos temporal de pruebas
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"  
# Si prefieres totalmente en memoria: "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Crear tablas de prueba antes de las ejecuciones
Base.metadata.create_all(bind=engine)


@pytest.fixture(scope="function")
def db_session():
    """Crea una sesión de base de datos aislada por cada test."""
    connection = engine.connect()
    transaction = connection.begin()
    session = TestingSessionLocal(bind=connection)
    yield session
    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture(scope="function") # type: ignore
def client(db_session):
    """Crea un cliente de prueba usando la base de datos de testing."""
    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as c:
        yield c
