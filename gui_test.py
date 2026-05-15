import tkinter as tk

from modules.client import add_client
from modules.client import search_client
from modules.client import delete_client
from modules.client import update_client
from modules.storage import save_records
from modules.storage import load_records



window = tk.Tk()

records = load_records()

window.title("Travel Management System")

window.geometry("400x450")


title_label = tk.Label(

    window,

    text="Travel Management System",

    font=("Arial", 16)
)

title_label.pack(pady=20)


# ADD CLIENT WINDOW
def open_add_client_window():

    add_window = tk.Toplevel(window)

    add_window.title("Add Client")

    add_window.geometry("300x300")


    tk.Label(add_window, text="Client ID").pack()

    id_entry = tk.Entry(add_window)

    id_entry.pack()


    tk.Label(add_window, text="Client Name").pack()

    name_entry = tk.Entry(add_window)

    name_entry.pack()


    tk.Label(add_window, text="Phone Number").pack()

    phone_entry = tk.Entry(add_window)

    phone_entry.pack()


    tk.Label(add_window, text="City").pack()

    city_entry = tk.Entry(add_window)

    city_entry.pack()


    def save_client():

        client = {

            "id": int(id_entry.get()),

            "type": "client",

            "name": name_entry.get(),

            "address_line_1": "",

            "address_line_2": "",

            "address_line_3": "",

            "city": city_entry.get(),

            "state": "",

            "zip_code": "",

            "country": "",

            "phone_number": phone_entry.get()
        }


        add_client(records, client)

        save_records(records)

        print(records)


    tk.Button(

        add_window,

        text="Save Client",

        command=save_client

    ).pack(pady=10)


# SEARCH CLIENT WINDOW
def open_search_client_window():

    search_window = tk.Toplevel(window)

    search_window.title("Search Client")

    search_window.geometry("300x300")


    tk.Label(search_window, text="Enter Client ID").pack()

    id_entry = tk.Entry(search_window)

    id_entry.pack()


    result_label = tk.Label(search_window, text="")

    result_label.pack(pady=20)


    def perform_search():

        client_id = int(id_entry.get())

        result = search_client(records, client_id)


        if result:

            result_text = (

                f"Name: {result['name']}\n"

                f"Phone: {result['phone_number']}\n"

                f"City: {result['city']}"
            )

        else:

            result_text = "Client not found"


        result_label.config(text=result_text)


    tk.Button(

        search_window,

        text="Search",

        command=perform_search

    ).pack(pady=10)

# DELETE CLIENT WINDOW
def open_delete_client_window():

    delete_window = tk.Toplevel(window)

    delete_window.title("Delete Client")

    delete_window.geometry("300x250")


    tk.Label(delete_window, text="Enter Client ID").pack()

    id_entry = tk.Entry(delete_window)

    id_entry.pack()


    result_label = tk.Label(delete_window, text="")

    result_label.pack(pady=20)


    def perform_delete():

        client_id = int(id_entry.get())

        result = delete_client(records, client_id)


        if result:

            save_records(records)

            result_label.config(text="Client deleted successfully")

        else:

            result_label.config(text="Client not found")


    tk.Button(

        delete_window,

        text="Delete",

        command=perform_delete

    ).pack(pady=10)

# UPDATE CLIENT WINDOW
def open_update_client_window():

    update_window = tk.Toplevel(window)

    update_window.title("Update Client")

    update_window.geometry("300x300")


    tk.Label(update_window, text="Enter Client ID").pack()

    id_entry = tk.Entry(update_window)

    id_entry.pack()


    tk.Label(update_window, text="Enter New Name").pack()

    name_entry = tk.Entry(update_window)

    name_entry.pack()


    result_label = tk.Label(update_window, text="")

    result_label.pack(pady=20)


    def perform_update():

        client_id = int(id_entry.get())

        new_name = name_entry.get()

        result = update_client(records, client_id, new_name)


        if result:

            save_records(records)

            result_label.config(text="Client updated successfully")

        else:

            result_label.config(text="Client not found")


    tk.Button(

        update_window,

        text="Update",

        command=perform_update

    ).pack(pady=10)

# ADD BUTTON
add_button = tk.Button(

    window,

    text="Add Client",

    width=20,

    height=2,

    command=open_add_client_window
)

add_button.pack(pady=10)


# SEARCH BUTTON
search_button = tk.Button(

    window,

    text="Search Client",

    width=20,

    height=2,

    command=open_search_client_window
)

search_button.pack(pady=10)

# DELETE BUTTON
delete_button = tk.Button(

    window,

    text="Delete Client",

    width=20,

    height=2,

    command=open_delete_client_window
)

delete_button.pack(pady=10)

# UPDATE BUTTON
update_button = tk.Button(

    window,

    text="Update Client",

    width=20,

    height=2,

    command=open_update_client_window
)

update_button.pack(pady=10)


# EXIT BUTTON
exit_button = tk.Button(

    window,

    text="Exit",

    width=20,

    height=2,

    command=window.destroy
)

exit_button.pack(pady=10)


window.mainloop()