from modules.flight import add_flight
from modules.flight import search_flight
from modules.flight import update_flight
from modules.flight import delete_flight


def test_add_flight():

    records = []

    flight = {

        "client_id": 1,

        "airline_id": 2,

        "date": "2026-06-01",

        "start_city": "Singapore",

        "end_city": "Tokyo"
    }

    add_flight(records, flight)

    assert len(records) == 1

    print("test_add_flight passed")


def test_search_flight():

    records = [

        {
            "client_id": 1,
            "airline_id": 2,
            "date": "2026-06-01",
            "start_city": "Singapore",
            "end_city": "Tokyo"
        }
    ]

    result = search_flight(records, 1)

    assert result["end_city"] == "Tokyo"

    print("test_search_flight passed")


def test_update_flight():

    records = [

        {
            "client_id": 1,
            "airline_id": 2,
            "date": "2026-06-01",
            "start_city": "Singapore",
            "end_city": "Tokyo"
        }
    ]

    update_flight(records, 1, "London")

    assert records[0]["end_city"] == "London"

    print("test_update_flight passed")


def test_delete_flight():

    records = [

        {
            "client_id": 1,
            "airline_id": 2,
            "date": "2026-06-01",
            "start_city": "Singapore",
            "end_city": "Tokyo"
        }
    ]

    delete_flight(records, 1)

    assert len(records) == 0

    print("test_delete_flight passed")


test_add_flight()

test_search_flight()

test_update_flight()

test_delete_flight()