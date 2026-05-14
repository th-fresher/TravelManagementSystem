from modules.client import add_client
from modules.client import search_client

from modules.airline import add_airline
from modules.airline import search_airline

from modules.flight import add_flight
from modules.flight import search_flight

from modules.storage import save_records
from modules.storage import load_records


records = load_records()


while True:

    print("\n=== Main Menu ===")

    print("1. Client Management")
    print("2. Airline Management")
    print("3. Flight Management")
    print("4. Exit")

    main_choice = input("Enter your choice: ")


    # CLIENT MENU
    if main_choice == "1":

        while True:

            print("\n--- Client Menu ---")

            print("1. Add Client")
            print("2. Search Client")
            print("3. Back")

            client_choice = input("Enter your choice: ")


            if client_choice == "1":

                client_id = int(input("Enter client ID: "))

                name = input("Enter client name: ")

                phone = input("Enter phone number: ")

                city = input("Enter city: ")


                client = {

                    "id": client_id,

                    "type": "client",

                    "name": name,

                    "address_line_1": "",
                    "address_line_2": "",
                    "address_line_3": "",

                    "city": city,
                    "state": "",
                    "zip_code": "",

                    "country": "",

                    "phone_number": phone
                }


                add_client(records, client)

                save_records(records)

                print("Client added successfully!")


            elif client_choice == "2":

                client_id = int(input("Enter client ID to search: "))

                result = search_client(records, client_id)

                print(result)


            elif client_choice == "3":

                break


            else:

                print("Invalid choice.")


    # AIRLINE MENU
    elif main_choice == "2":

        while True:

            print("\n--- Airline Menu ---")

            print("1. Add Airline")
            print("2. Search Airline")
            print("3. Back")

            airline_choice = input("Enter your choice: ")


            if airline_choice == "1":

                airline_id = int(input("Enter airline ID: "))

                company_name = input("Enter company name: ")


                airline = {

                    "id": airline_id,

                    "type": "airline",

                    "company_name": company_name
                }


                add_airline(records, airline)

                save_records(records)

                print("Airline added successfully!")


            elif airline_choice == "2":

                airline_id = int(input("Enter airline ID to search: "))

                result = search_airline(records, airline_id)

                print(result)


            elif airline_choice == "3":

                break


            else:

                print("Invalid choice.")


    # FLIGHT MENU
    elif main_choice == "3":

        while True:

            print("\n--- Flight Menu ---")

            print("1. Add Flight")
            print("2. Search Flight")
            print("3. Back")

            flight_choice = input("Enter your choice: ")


            if flight_choice == "1":

                client_id = int(input("Enter client ID: "))

                airline_id = int(input("Enter airline ID: "))

                date = input("Enter date: ")

                start_city = input("Enter start city: ")

                end_city = input("Enter end city: ")


                flight = {

                    "client_id": client_id,

                    "airline_id": airline_id,

                    "date": date,

                    "start_city": start_city,

                    "end_city": end_city
                }


                add_flight(records, flight)

                save_records(records)

                print("Flight added successfully!")


            elif flight_choice == "2":

                client_id = int(input("Enter client ID to search: "))

                result = search_flight(records, client_id)

                print(result)


            elif flight_choice == "3":

                break


            else:

                print("Invalid choice.")


    elif main_choice == "4":

        save_records(records)

        print("Goodbye!")

        break


    else:

        print("Invalid choice.")