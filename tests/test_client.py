from modules.client import add_client
from modules.client import search_client
from modules.client import update_client
from modules.client import delete_client


def test_add_client():

    records = []

    client = {

        "id": 1,

        "name": "Tom"
    }

    add_client(records, client)

    assert len(records) == 1

    print("test_add_client passed")


def test_search_client():

    records = [

        {
            "id": 1,
            "name": "Tom"
        }
    ]

    result = search_client(records, 1)

    assert result["name"] == "Tom"

    print("test_search_client passed")


def test_update_client():

    records = [

        {
            "id": 1,
            "name": "Tom"
        }
    ]

    update_client(records, 1, "Jack")

    assert records[0]["name"] == "Jack"

    print("test_update_client passed")


def test_delete_client():

    records = [

        {
            "id": 1,
            "name": "Tom"
        }
    ]

    delete_client(records, 1)

    assert len(records) == 0

    print("test_delete_client passed")


test_add_client()

test_search_client()

test_update_client()

test_delete_client()