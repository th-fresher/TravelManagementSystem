def add_airline(records, airline):

    records.append(airline)


def search_airline(records, airline_id):

    for airline in records:

        if airline["id"] == airline_id:
            return airline

    return None


def update_airline(records, airline_id, new_name):

    for airline in records:

        if airline["id"] == airline_id:

            airline["company_name"] = new_name

            return True

    return False


def delete_airline(records, airline_id):

    for airline in records:

        if airline["id"] == airline_id:

            records.remove(airline)

            return True

    return False