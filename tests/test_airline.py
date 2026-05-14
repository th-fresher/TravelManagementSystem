from modules.airline import add_airline
from modules.airline import search_airline
from modules.airline import update_airline
from modules.airline import delete_airline


def test_add_airline():

    records = []

    airline = {

        "id": 1,

        "company_name": "Singapore Airlines"
    }

    add_airline(records, airline)

    assert len(records) == 1

    print("test_add_airline passed")


def test_search_airline():

    records = [

        {
            "id": 1,
            "company_name": "Singapore Airlines"
        }
    ]

    result = search_airline(records, 1)

    assert result["company_name"] == "Singapore Airlines"

    print("test_search_airline passed")


def test_update_airline():

    records = [

        {
            "id": 1,
            "company_name": "Singapore Airlines"
        }
    ]

    update_airline(records, 1, "Qatar Airways")

    assert records[0]["company_name"] == "Qatar Airways"

    print("test_update_airline passed")


def test_delete_airline():

    records = [

        {
            "id": 1,
            "company_name": "Singapore Airlines"
        }
    ]

    delete_airline(records, 1)

    assert len(records) == 0

    print("test_delete_airline passed")


test_add_airline()

test_search_airline()

test_update_airline()

test_delete_airline()