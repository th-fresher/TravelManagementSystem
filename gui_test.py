import tkinter as tk

from modules.client import add_client

window = tk.Tk()

records = []

window.title("Travel Management System")

window.geometry("400x300")


title_label = tk.Label(

    window,

    text="Travel Management System",

    font=("Arial", 16)
)

title_label.pack(pady=20)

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

        print(records)


    tk.Button(

        add_window,

        text="Save Client",

        command=save_client

    ).pack(pady=10)



add_button = tk.Button(

    window,

    text="Add Client",

    width=20,

    height=2,

    command=open_add_client_window
)



search_button = tk.Button(

    window,

    text="Search Client",

    width=20,

    height=2
)

search_button.pack(pady=10)


exit_button = tk.Button(

    window,

    text="Exit",

    width=20,

    height=2,

    command=window.destroy
)

exit_button.pack(pady=10)


window.mainloop()