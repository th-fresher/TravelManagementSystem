def add_flight(records, flight):

    records.append(flight)


def search_flight(records, client_id):

    for flight in records:

        if flight["client_id"] == client_id:
            return flight

    return None


def update_flight(records, client_id, new_end_city):

    for flight in records:

        if flight["client_id"] == client_id:

            flight["end_city"] = new_end_city

            return True

    return False


def delete_flight(records, client_id):

    for flight in records:

        if flight["client_id"] == client_id:

            records.remove(flight)

            return True

    return False