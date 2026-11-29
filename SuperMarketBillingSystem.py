#Importing Libraries
import tkinter as tk
import random
from datetime import datetime
from PIL import Image, ImageTk
from tkinter import messagebox


#Making the GUI
root = tk.Tk()
root.iconbitmap("icon.ico")
logo = ImageTk.PhotoImage(Image.open("icon.png"))
root.iconphoto(True, logo)
root.title("ABC SUPERMARKET BILLING SYSTEM")
root.geometry("1080x720")


#Adding the background image
image = Image.open("img.png")
image = image.resize((1080, 720))

photo = ImageTk.PhotoImage(image)

bg = tk.Label(root, image=photo)
bg.place(x=0, y=0, width=1080, height=720)


#Creating the header frame
header = tk.Frame(root, bg="#2D6A4F", height=60)
header.pack(fill="x")

header.pack_propagate(False)

title = tk.Label(
    header,
    text="ABC SUPER MARKET BILLING SYSTEM",
    bg="#2D6A4F",
    fg="white",
    font=("Arial", 20, "bold")
)

title.pack(expand=True)


#Creating the Entry frame, Bill frame and Button frame
left_frame = tk.Frame(root,bg="#E8F5E9",bd=2,width=350,height=500)
left_frame.pack(padx=20,pady=20,side="left")
left_frame.grid_propagate(False)

right_frame = tk.Frame(root,bg="#FFF8E7",bd=2,width=400,height=500)
right_frame.pack(padx=20,pady=20,side="left")
right_frame.grid_propagate(False)


bill_frame = tk.Frame(right_frame,bg="#FFF8E7",bd=2,width=400,height=460)
bill_frame.pack(side="top")
bill_frame.pack_propagate(False)

bill_text = tk.Text(
    bill_frame,
    width=48,
    height=28,
    font=("Courier New", 10),
    bg="#FFF8E7",
    bd=2
)

bill_text.pack(fill="both", expand=True)

button_frame = tk.Frame(right_frame,bg="#D9EAD3",width=400,height=40)
button_frame.pack(side="bottom")
button_frame.pack_propagate(False)


#Creating the entry labels
customer_label = tk.Label(left_frame, text="Customer Name", bg="#E8F5E9", fg="#1B4332")
customer_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

customer_entry = tk.Entry(left_frame,width=30)
customer_entry.grid(row=0, column=1, padx=10, pady=10)

mobile_label = tk.Label(left_frame, text="Mobile Number", bg="#E8F5E9", fg="#1B4332")
mobile_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")

mobile_entry = tk.Entry(left_frame,width=30)
mobile_entry.grid(row=1, column=1, padx=10, pady=10)

rice_label = tk.Label(left_frame, text="Rice ₹60", bg="#E8F5E9", fg="#1B4332")
rice_label.grid(row=2, column=0, padx=10, pady=10, sticky="w")

rice_entry = tk.Entry(left_frame,width=5)
rice_entry.grid(row=2, column=1, padx=10, pady=10)

sugar_label = tk.Label(left_frame, text="Sugar ₹45", bg="#E8F5E9", fg="#1B4332")
sugar_label.grid(row=3, column=0, padx=10, pady=10, sticky="w")

sugar_entry = tk.Entry(left_frame,width=5)
sugar_entry.grid(row=3, column=1, padx=10, pady=10)

oil_label = tk.Label(left_frame, text="Oil ₹150", bg="#E8F5E9", fg="#1B4332")
oil_label.grid(row=4, column=0, padx=10, pady=10, sticky="w")

oil_entry = tk.Entry(left_frame,width=5)
oil_entry.grid(row=4, column=1, padx=10, pady=10)

milk_label = tk.Label(left_frame, text="Milk ₹20", bg="#E8F5E9", fg="#1B4332")
milk_label.grid(row=5, column=0, padx=10, pady=10, sticky="w")

milk_entry = tk.Entry(left_frame,width=5)
milk_entry.grid(row=5, column=1, padx=10, pady=10)

tea_label = tk.Label(left_frame, text="Tea ₹120", bg="#E8F5E9", fg="#1B4332")
tea_label.grid(row=6, column=0, padx=10, pady=10, sticky="w")

tea_entry = tk.Entry(left_frame,width=5)
tea_entry.grid(row=6, column=1, padx=10, pady=10)

soap_label = tk.Label(left_frame, text="Soap ₹40", bg="#E8F5E9", fg="#1B4332")
soap_label.grid(row=7, column=0, padx=10, pady=10, sticky="w")

soap_entry = tk.Entry(left_frame,width=5)
soap_entry.grid(row=7, column=1, padx=10, pady=10)

shampoo_label = tk.Label(left_frame, text="Shampoo ₹180", bg="#E8F5E9", fg="#1B4332")
shampoo_label.grid(row=8, column=0, padx=10, pady=10, sticky="w")

shampoo_entry = tk.Entry(left_frame,width=5)
shampoo_entry.grid(row=8, column=1, padx=10, pady=10)

bournvita_label = tk.Label(left_frame, text="Bournvita ₹20", bg="#E8F5E9", fg="#1B4332")
bournvita_label.grid(row=9, column=0, padx=10, pady=10, sticky="w")

bournvita_entry = tk.Entry(left_frame,width=5)
bournvita_entry.grid(row=9, column=1, padx=10, pady=10)

coffee_label = tk.Label(left_frame, text="Coffee ₹140", bg="#E8F5E9", fg="#1B4332")
coffee_label.grid(row=10, column=0, padx=10, pady=10, sticky="w")

coffee_entry = tk.Entry(left_frame,width=5)
coffee_entry.grid(row=10, column=1, padx=10, pady=10)

chocolate_label = tk.Label(left_frame, text="Chocolate ₹25", bg="#E8F5E9", fg="#1B4332")
chocolate_label.grid(row=11, column=0, padx=10, pady=10, sticky="w")

chocolate_entry = tk.Entry(left_frame,width=5)
chocolate_entry.grid(row=11, column=1, padx=10, pady=10)


#Functions to carry out operations when the buttons are clicked
def generate_bill():

    global customer_name, mobile_no
    global rice_qty, rice_total
    global sugar_qty, sugar_total
    global oil_qty, oil_total
    global milk_qty, milk_total
    global tea_qty, tea_total
    global soap_qty, soap_total
    global shampoo_qty, shampoo_total
    global bournvita_qty, bournvita_total
    global coffee_qty, coffee_total
    global chocolate_qty, chocolate_total

    
    customer_name = customer_entry.get()
    mobile_no = mobile_entry.get()

   
    rice_qty = int(rice_entry.get() or 0)
    rice_total = rice_qty * 60

    sugar_qty = int(sugar_entry.get() or 0)
    sugar_total = sugar_qty * 45

    oil_qty = int(oil_entry.get() or 0 )
    oil_total = oil_qty * 150

    milk_qty = int(milk_entry.get() or 0)
    milk_total = milk_qty * 20

    tea_qty = int(tea_entry.get() or 0)
    tea_total = tea_qty * 120

    soap_qty = int(soap_entry.get() or 0)
    soap_total = soap_qty * 40

    shampoo_qty = int(shampoo_entry.get() or 0)
    shampoo_total = shampoo_qty * 180

    bournvita_qty = int(bournvita_entry.get() or 0)
    bournvita_total = bournvita_qty * 20

    coffee_qty = int(coffee_entry.get() or 0)
    coffee_total = coffee_qty * 140

    chocolate_qty = int(chocolate_entry.get() or 0)
    chocolate_total = chocolate_qty * 25

    
    bill_no = random.randint(10000, 99999)

    now = datetime.now()
    date = now.strftime("%d-%m-%Y")
    time = now.strftime("%I:%M:%S %p")

    
    bill_text.config(state="normal")
    bill_text.delete(1.0, tk.END)

    bill_text.insert(tk.END, "=" * 42 + "\n")
    bill_text.insert(tk.END, "\tABC SUPER MARKET\n")
    bill_text.insert(tk.END, "=" * 42 + "\n")
    bill_text.insert(tk.END, f"Bill No : {bill_no}\n")
    bill_text.insert(tk.END, f"Date    : {date}\n")
    bill_text.insert(tk.END, f"Time    : {time}\n")
    bill_text.insert(tk.END, f"Customer: {customer_name}\n")
    bill_text.insert(tk.END, f"Mobile  : {mobile_no}\n")
    bill_text.insert(tk.END, "=" * 42 + "\n")
    bill_text.insert(tk.END, f"{'Item':<15}{'Qty':<8}{'Amount'}\n")
    bill_text.insert(tk.END, "=" * 42 + "\n")
    bill_text.config(state="disabled")

    
    products = [
        ["Rice", rice_qty, rice_total],
        ["Sugar", sugar_qty, sugar_total],
        ["Oil", oil_qty, oil_total],
        ["Milk", milk_qty, milk_total],
        ["Tea", tea_qty, tea_total],
        ["Soap", soap_qty, soap_total],
        ["Shampoo", shampoo_qty, shampoo_total],
        ["Bournvita", bournvita_qty, bournvita_total],
        ["Coffee", coffee_qty, coffee_total],
        ["Chocolate", chocolate_qty, chocolate_total]
    ]

    bill_text.config(state="normal")
    for name, qty, total in products:
        if qty > 0:
            bill_text.insert(
                tk.END,
                f"{name:<15}{qty:<8}₹{total:.2f}\n"
            )
    bill_text.config(state="disabled")

def subtotal():
    bill_text.config(state="normal")
    global subtotal
    subtotal = rice_total+sugar_total+oil_total+milk_total+tea_total+soap_total+shampoo_total+bournvita_total+coffee_total+chocolate_total
    bill_text.insert(tk.END, "=" * 42 + "\n")
    bill_text.insert(tk.END, f"{'Subtotal':<20}₹{subtotal:.2f}\n")
    bill_text.config(state="disabled")

def grand_total():
    bill_text.config(state="normal")
    global subtotal
    dis_amt=subtotal*0.10
    discounted_amt=subtotal-dis_amt
    gst_amt=discounted_amt*0.05
    final_total=discounted_amt+gst_amt
    bill_text.insert(tk.END, "-" * 42 + "\n")
    bill_text.insert(tk.END, f"{'Discount(10%)':<20}₹{dis_amt:.2f}\n")
    bill_text.insert(tk.END, f"{'GST(5%)':<20}₹{gst_amt:.2f}\n")
    bill_text.insert(tk.END, "=" * 42 + "\n")
    bill_text.insert(tk.END, f"{'Grand Total':<20}₹{final_total:.2f}\n")    
    bill_text.insert(tk.END, "=" * 42 + "\n")
    bill_text.insert(tk.END, "\tTHANK YOU! VISIT AGAIN!\n")
    bill_text.config(state="disabled")

def save_bill():
    with open("bill.txt", "w", encoding="utf-8") as file:
        file.write(bill_text.get(1.0, tk.END))

def clear_bill():
    bill_text.config(state="normal")
    bill_text.delete(1.0, tk.END)
    bill_text.config(state="disabled")

def new_bill():

    customer_entry.delete(0, tk.END)
    mobile_entry.delete(0, tk.END)

    rice_entry.delete(0, tk.END)
    sugar_entry.delete(0, tk.END)
    oil_entry.delete(0, tk.END)
    milk_entry.delete(0, tk.END)
    tea_entry.delete(0, tk.END)
    soap_entry.delete(0, tk.END)
    shampoo_entry.delete(0, tk.END)
    bournvita_entry.delete(0, tk.END)
    coffee_entry.delete(0, tk.END)
    chocolate_entry.delete(0, tk.END)

    bill_text.config(state="normal")
    bill_text.delete(1.0, tk.END)
    bill_text.config(state="disabled")

def about():
    messagebox.showinfo(
        "About",
        "This application provides an efficient solution for grocery billing by automating price calculations, bill generation, and invoice storage.\n\n"
        "Built using Python and Tkinter, it offers a simple and organized interface suitable for small retail businesses."
    )

def exit_app():
    root.destroy()


#Creating buttons that run the functions when they are clicked
generate_button = tk.Button(button_frame,text="Generate",bg="#4CAF50",fg="#1B4332",command=generate_bill)
generate_button.pack(side="left",padx=3,pady=1)

save_button = tk.Button(button_frame,text="Save",bg="#4CAF50",fg="#1B4332",command=save_bill)
save_button.pack(side="left",padx=3,pady=1)

calculate_button = tk.Button(button_frame,text="Total",bg="#4CAF50",fg="#1B4332",command=subtotal)
calculate_button.pack(side="left",padx=3,pady=1)

discount_button = tk.Button(button_frame,text="Discount",bg="#4CAF50",fg="#1B4332",command=grand_total)
discount_button.pack(side="left",padx=3,pady=1)

clear_button = tk.Button(button_frame,text="Clear",bg="#4CAF50",fg="#1B4332",command=clear_bill)
clear_button.pack(side="left",padx=3,pady=1)

new_button = tk.Button(button_frame,text="New",bg="#4CAF50",fg="#1B4332",command=new_bill)
new_button.pack(side="left",padx=3,pady=1)

about_button = tk.Button(button_frame,text="About",bg="#4CAF50",fg="#1B4332",command=about)
about_button.pack(side="left",padx=3,pady=1)

exit_button = tk.Button(button_frame,text="Exit",bg="#4CAF50",fg="#1B4332",command=exit_app)
exit_button.pack(side="left",padx=3,pady=1)



root.mainloop()