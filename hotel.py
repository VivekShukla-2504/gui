import tkinter as tk
import datetime
import math

class HotelManagementSystem:
    def __init__(self, master):
        self.master = master
        master.title("Hotel Management System")

        # Name field
        self.label_name = tk.Label(master, text="Name:")
        self.label_name.grid(row=0, column=0, sticky="w")
        self.entry_name = tk.Entry(master)
        self.entry_name.grid(row=0, column=1)

        # Address field
        self.label_address = tk.Label(master, text="Address:")
        self.label_address.grid(row=1, column=0, sticky="w")
        self.entry_address = tk.Entry(master)
        self.entry_address.grid(row=1, column=1)

        # Check-in date field
        self.label_checkin = tk.Label(master, text="Check-in Date:")
        self.label_checkin.grid(row=2, column=0, sticky="w")
        self.entry_checkin = tk.Entry(master)
        self.entry_checkin.grid(row=2, column=1)

        # Check-out date field
        self.label_checkout = tk.Label(master, text="Check-out Date:")
        self.label_checkout.grid(row=3, column=0, sticky="w")
        self.entry_checkout = tk.Entry(master)
        self.entry_checkout.grid(row=3, column=1)

        # Room type field
        self.label_roomtype = tk.Label(master, text="Room Type:")
        self.label_roomtype.grid(row=4, column=0, sticky="w")
        self.var_roomtype = tk.StringVar()
        self.var_roomtype.set("Single")
        self.radio_single = tk.Radiobutton(master, text="Single", variable=self.var_roomtype, value="Single")
        self.radio_single.grid(row=4, column=1, sticky="w")
        self.radio_double = tk.Radiobutton(master, text="Double", variable=self.var_roomtype, value="Double")
        self.radio_double.grid(row=5, column=1, sticky="w")
        self.radio_suite = tk.Radiobutton(master, text="Suite", variable=self.var_roomtype, value="Suite")
        self.radio_suite.grid(row=6, column=1, sticky="w")

        # Extras field
        self.label_extras = tk.Label(master, text="Extras:")
        self.label_extras.grid(row=7, column=0, sticky="w")
        self.check_breakfast = tk.BooleanVar()
        self.check_breakfast.set(False)
        self.check_parking = tk.BooleanVar()
        self.check_parking.set(False)
        self.check_wifi = tk.BooleanVar()
        self.check_wifi.set(False)
        self.checkbutton_breakfast = tk.Checkbutton(master, text="Breakfast (+$10)", variable=self.check_breakfast)
        self.checkbutton_breakfast.grid(row=7, column=1, sticky="w")
        self.checkbutton_parking = tk.Checkbutton(master, text="Parking (+$15)", variable=self.check_parking)
        self.checkbutton_parking.grid(row=8, column=1, sticky="w")
        self.checkbutton_wifi = tk.Checkbutton(master, text="Wifi (+$5)", variable=self.check_wifi)
        self.checkbutton_wifi.grid(row=9, column=1, sticky="w")

        # Total price field
        self.label_totalprice = tk.Label(master, text="Total Price:")
        self.label_totalprice.grid(row=10, column=0, sticky="w")
        self.entry_totalprice = tk.Entry(master, state="readonly")

    def calculate_total_price(self):
    # Get input values
     name = self.entry_name.get()
     address = self.entry_address.get()
     checkin = self.entry_checkin.get()
     checkout = self.entry_checkout.get()
     roomtype = self.var_roomtype.get()
     breakfast = self.check_breakfast.get()
     parking = self.check_parking.get()
     wifi = self.check_wifi.get()

    # Calculate total price based on room type and extras
     price = 0
     if roomtype == "Single":
         price = 100
     elif roomtype == "Double":
         price = 150
     elif roomtype == "Suite":
         price = 200

     if breakfast:
         price += 10
     if parking:
         price += 15
     if wifi:
         price += 5

    # Update total price field
     self.entry_totalprice.config(state="normal")
     self.entry_totalprice.delete(0, tk.END)
     self.entry_totalprice.insert(0, f"${price:.2f}")
     self.entry_totalprice.config(state="readonly")
    def exit_program(self):
     self.master.destroy()

    def __init__(self, master):
        self.master = master
        master.title("Hotel Management System")
        master.geometry("500x500")

        # Labels
        self.label_name = tk.Label(master, text="Name:")
        self.label_name.grid(row=0, column=0)

        self.label_address = tk.Label(master, text="Address:")
        self.label_address.grid(row=1, column=0)

        self.label_checkin = tk.Label(master, text="Check-in date:")
        self.label_checkin.grid(row=2, column=0)

        self.label_checkout = tk.Label(master, text="Check-out date:")
        self.label_checkout.grid(row=3, column=0)

        self.label_roomtype = tk.Label(master, text="Room type:")
        self.label_roomtype.grid(row=4, column=0)

        self.label_extras = tk.Label(master, text="Extras:")
        self.label_extras.grid(row=5, column=0)

        self.label_totalprice = tk.Label(master, text="Total price:")
        self.label_totalprice.grid(row=6, column=0)

        # Entry fields
        self.entry_name = tk.Entry(master)
        self.entry_name.grid(row=0, column=1)

        self.entry_address = tk.Entry(master)
        self.entry_address.grid(row=1, column=1)

        self.entry_checkin = tk.Entry(master)
        self.entry_checkin.grid(row=2, column=1)

        self.entry_checkout = tk.Entry(master)
        self.entry_checkout.grid(row=3, column=1)

        self.var_roomtype = tk.StringVar(value="Single")
        self.radio_single = tk.Radiobutton(master, text="Single", variable=self.var_roomtype, value="Single")
        self.radio_double = tk.Radiobutton(master, text="Double", variable=self.var_roomtype, value="Double")
        self.radio_suite = tk.Radiobutton(master, text="Suite", variable=self.var_roomtype, value="Suite")
        self.radio_single.grid(row=4, column=1)
        self.radio_double.grid(row=4, column=2)
        self.radio_suite.grid(row=4, column=3)

        self.check_breakfast = tk.BooleanVar()
        self.check_parking = tk.BooleanVar()
        self.check_wifi = tk.BooleanVar()
        self.check_breakfast.set(False)
        self.check_parking.set(False)
        self.check_wifi.set(False)
        self.checkbox_breakfast = tk.Checkbutton(master, text="Breakfast", variable=self.check_breakfast)
        self.checkbox_parking = tk.Checkbutton(master, text="Parking", variable=self.check_parking)
        self.checkbox_wifi = tk.Checkbutton(master, text="WiFi", variable=self.check_wifi)
        self.checkbox_breakfast.grid(row=5, column=1)
        self.checkbox_parking.grid(row=5, column=2)
        self.checkbox_wifi.grid(row=5, column=3)

        self.entry_totalprice = tk.Entry(master, state="readonly")
        self.entry_totalprice.grid(row=6, column=1)

        # Buttons
        self.button_calculate = tk.Button(master, text="Calculate", command=self.calculate_total_price)
        self.button_calculate.grid(row=7, column=0)
        self.button_clear = tk.Button(master, text="Clear", command=self.clear_fields)
        self.button_clear.grid(row=7, column=1)

        self.button_exit = tk.Button(master, text="Exit", command=self.exit_program)
        self.button_exit.grid(row=7, column=2)


def calculate_total_price(self):
    # Get input values
    name = self.entry_name.get()
    address = self.entry_address.get()
    checkin = self.entry_checkin.get()
    checkout = self.entry_checkout.get()
    roomtype = self.var_roomtype.get()
    breakfast = self.check_breakfast.get()
    parking = self.check_parking.get()
    wifi = self.check_wifi.get()

    # Calculate total price based on room type and extras
    price = 0
    if roomtype == "Single":
        price = 100
    elif roomtype == "Double":
        price = 150
    elif roomtype == "Suite":
        price = 200

    if breakfast:
        price += 10
    if parking:
        price += 15
    if wifi:
        price += 5

    # Update total price field
    self.entry_totalprice.config(state="normal")
    self.entry_totalprice.delete(0, tk.END)
    self.entry_totalprice.insert(0, f"${price:.2f}")
    self.entry_totalprice.config(state="readonly")

def clear_fields(self):
    # Clear all input fields
    self.entry_name.delete(0, tk.END)
    self.entry_address.delete(0, tk.END)
    self.entry_checkin.delete(0, tk.END)
    self.entry_checkout.delete(0, tk.END)
    self.radio_single.select()
    self.check_breakfast.set(False)
    self.check_parking.set(False)
    self.check_wifi.set(False)
    self.entry_totalprice.config(state="normal")
    self.entry_totalprice.delete(0, tk.END)
    self.entry_totalprice.config(state="readonly")

def exit_program(self):
    self.master.destroy()

root = tk.Tk()


hms = HotelManagementSystem(root)


root.mainloop()


def __init__(self, master):
        self.master = master
        master.title("Hotel Management System")

        # Name field
        self.label_name = tk.Label(master, text="Name:")
        self.label_name.grid(row=0, column=0, sticky="w")
        self.entry_name = tk.Entry(master)
        self.entry_name.grid(row=0, column=1)

        # Address field
        self.label_address = tk.Label(master, text="Address:")
        self.label_address.grid(row=1, column=0, sticky="w")
        self.entry_address = tk.Entry(master)
        self.entry_address.grid(row=1, column=1)

        # Check-in date field
        self.label_checkin = tk.Label(master, text="Check-in Date:")
        self.label_checkin.grid(row=2, column=0, sticky="w")
        self.entry_checkin = tk.Entry(master)
        self.entry_checkin.grid(row=2, column=1)

        # Check-out date field
        self.label_checkout = tk.Label(master, text="Check-out Date:")
        self.label_checkout.grid(row=3, column=0, sticky="w")
        self.entry_checkout = tk.Entry(master)
        self.entry_checkout.grid(row=3, column=1)

        # Room type field
        self.label_roomtype = tk.Label(master, text="Room Type:")
        self.label_roomtype.grid(row=4, column=0, sticky="w")
        self.var_roomtype = tk.StringVar()
        self.var_roomtype.set("Single")
        self.radio_single = tk.Radiobutton(master, text="Single", variable=self.var_roomtype, value="Single")
        self.radio_single.grid(row=4, column=1, sticky="w")
        self.radio_double = tk.Radiobutton(master, text="Double", variable=self.var_roomtype, value="Double")
        self.radio_double.grid(row=5, column=1, sticky="w")
        self.radio_suite = tk.Radiobutton(master, text="Suite", variable=self.var_roomtype, value="Suite")
        self.radio_suite.grid(row=6, column=1, sticky="w")

        # Extras field
        self.label_extras = tk.Label(master, text="Extras:")
        self.label_extras.grid(row=7, column=0, sticky="w")
        self.check_breakfast = tk.BooleanVar()
        self.check_breakfast.set(False)
        self.check_parking = tk.BooleanVar()
        self.check_parking.set(False)
        self.check_wifi = tk.BooleanVar()
        self.check_wifi.set(False)
        self.checkbutton_breakfast = tk.Checkbutton(master, text="Breakfast (+$10)", variable=self.check_breakfast)
        self.checkbutton_breakfast.grid(row=7, column=1, sticky="w")
        self.checkbutton_parking = tk.Checkbutton(master, text="Parking (+$15)", variable=self.check_parking)
        self.checkbutton_parking.grid(row=8, column=1, sticky="w")
        self.checkbutton_wifi = tk.Checkbutton(master, text="Wifi (+$5)", variable=self.check_wifi)
        self.checkbutton_wifi.grid(row=9, column=1, sticky="w")

        # Total price field
        self.label_totalprice = tk.Label(master, text="Total Price:")
        self.label_totalprice.grid(row=10, column=0, sticky="w")
        self.entry_totalprice = tk.Entry(master, state="readonly")



        def calculate_price(self, *args):
          base_price = 0
          if self.var_roomtype.get() == "Single":
             base_price = 50
          elif self.var_roomtype.get() == "Double":
             base_price = 75
          elif self.var_roomtype.get() == "Suite":
             base_price = 100

          extras_price = 0
          if self.check_breakfast.get():
             extras_price += 10
          if self.check_parking.get():
             extras_price += 15
          if self.check_wifi.get():
             extras_price += 5

        # Calculate number of days
          checkin = datetime.datetime.strptime(self.entry_checkin.get(), "%m/%d/%Y")
          checkout = datetime.datetime.strptime(self.entry_checkout.get(), "%m/%d/%Y")
          delta = checkout - checkin
          days = delta.days

          total_price = base_price * days + extras_price

          self.entry_totalprice.config(state="normal")
          self.entry_totalprice.delete(0, tk.END)
          self.entry_totalprice.insert(0, f"${total_price:.2f}")
          self.entry_totalprice.config(state="readonly")

