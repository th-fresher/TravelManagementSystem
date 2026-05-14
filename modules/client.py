def add_client(records, client):

    records.append(client)

def search_client(records, client_id):

    for client in records:

        if client["id"] == client_id:
            return client

    return None


def delete_client(records, client_id):

    for client in records:

        if client["id"] == client_id:
            records.remove(client)
            return True

        return False

def update_client(records, client_id, new_name):

    for client in records:

        if client["id"] == client_id:
            client["name"] = new_name
            return True

    return False









[
    {
        "id": 1,
        "name": "Tom"
    },
    {
        "id": 2,
        "name": "Jack"

    }
]


