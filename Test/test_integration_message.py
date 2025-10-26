def test_integration_create_and_get_messages(client):
    """
    Prueba de integración:
    Crea un mensaje con POST y luego verifica que aparezca en el listado GET.
    """

    #Crear un nuevo mensaje
    payload = {
        "session_id": "session-integration-001",
        "content": "Mensaje integrado de prueba",
        "sender": "system"
    }

    post_response = client.post("/messages/", json=payload)
    assert post_response.status_code == 201

    post_data = post_response.json()
    assert post_data["status"] == "success"
    created_message = post_data["data"]

    # Validar datos del POST
    assert created_message["content"] == payload["content"]
    assert created_message["session_id"] == payload["session_id"]

    #Obtener todos los mensajes
    get_response = client.get("/messages/")
    assert get_response.status_code == 200

    get_data = get_response.json()
    assert isinstance(get_data, list)
    assert len(get_data) > 0

    # Buscar el mensaje recién creado dentro de la lista
    found = False
    for item in get_data:
        if item["data"]["message_id"] == created_message["message_id"]:
            found = True
            assert item["data"]["content"] == payload["content"]
            assert item["data"]["sender"] == payload["sender"]
            break

    assert found, "El mensaje creado no se encontró en la lista GET."

