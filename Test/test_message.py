def test_create_message(client):
    payload = {
        "session_id": "session-001",
        "content": "Hola, este es un test",
        "sender": "user"
    }

    response = client.post("/messages/", json=payload)
    data = response.json()

    assert response.status_code == 201
    assert data["status"] == "success"
    assert "message_id" in data["data"]
    assert data["data"]["content"] == payload["content"]


def test_get_messages(client):
    # Crear un mensaje primero
    payload = {
        "session_id": "session-002",
        "content": "Mensaje de prueba",
        "sender": "system"
    }
    client.post("/messages/", json=payload)

    # Consultar todos los mensajes
    response = client.get("/messages/")
    data = response.json()

    print("Respuesta GET:", data)

    assert response.status_code == 200
    assert isinstance(data, list)
    assert len(data) > 0

    message_wrapper = data[0]
    assert "status" in message_wrapper
    assert message_wrapper["status"] == "success"

    message_data = message_wrapper["data"]
    assert "content" in message_data
    assert message_data["content"] == payload["content"]
    assert message_data["sender"] == payload["sender"]
    assert "metadata" in message_data

