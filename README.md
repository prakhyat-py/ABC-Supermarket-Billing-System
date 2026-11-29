# ABC Supermarket Billing System

A Python-based supermarket billing application built using Tkinter. The application provides a graphical user interface (GUI) to manage grocery billing, calculate item prices, apply discounts and GST, and generate customer bills.

## 1. Project Overview

The ABC Supermarket Billing System is a desktop application designed to simplify the billing process for small retail businesses.

It allows the user to enter customer details, select grocery quantities, automatically calculate prices, and generate a formatted bill containing the purchase details and final payable amount.

## 2. Features

- **Customer Details:** Enter customer name and mobile number.
- **Product Selection:** Enter quantities for available grocery products.
- **Automatic Price Calculation:** Calculate the total price based on product quantities and fixed prices.
- **Bill Generation:** Generate a formatted bill with customer details, bill number, date, and time.
- **Subtotal Calculation:** Calculate the total cost of purchased items.
- **Discount:** Apply a 10% discount to the subtotal.
- **GST Calculation:** Apply 5% GST after deducting the discount.
- **Grand Total:** Calculate the final payable amount.
- **Save Bill:** Save the generated bill as a text file.
- **New Bill:** Clear the current entries to create another bill.
- **About Section:** Display application information.
- **Exit:** Close the application.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | GUI development |
| Pillow (PIL) | Image handling and display |
| Random | Generation of random bill numbers |
| Datetime | Retrieving current date and time |

## 4. Product Catalogue

The application includes the following products with predefined prices:

| Product | Price (₹) |
|---|---:|
| Rice | 60 |
| Sugar | 45 |
| Oil | 150 |
| Milk | 20 |
| Tea | 120 |
| Soap | 40 |
| Shampoo | 180 |
| Bournvita | 20 |
| Coffee | 140 |
| Chocolate | 25 |

## 5. Installation and Setup

### Prerequisites

- Python 3.x installed on your system.
- Visual Studio Code or any Python-supported IDE.
- Required Python library: Pillow.

### Step 1: Clone the Repository

```bash
git clone <repository-url>
```

### Step 2: Navigate to the Project Directory

```bash
cd ABC-Supermarket-Billing-System
```

### Step 3: Install Dependencies

```bash
pip install pillow
```

### Step 4: Run the Application

```bash
python main.py
```

## 6. Project File Structure

```text
ABC-Supermarket-Billing-System/
│
├── main.py
├── icon.ico
├── icon.png
├── img.png
├── bill.txt
└── README.md
```

**File descriptions:**
- `main.py` – Main Python application containing the GUI and billing logic.
- `icon.ico` – Application window icon.
- `icon.png` – Application logo.
- `img.png` – Background image.
- `bill.txt` – Stores the saved bill.
- `README.md` – Project documentation.

## 7. Billing Calculation

The application follows this calculation sequence:

1. Calculate the individual product amounts:

   `Item Total = Quantity × Unit Price`

2. Calculate the subtotal:

   `Subtotal = Sum of all Item Totals`

3. Calculate the discount:

   `Discount = Subtotal × 10%`

4. Calculate the discounted amount:

   `Discounted Amount = Subtotal - Discount`

5. Calculate GST:

   `GST = Discounted Amount × 5%`

6. Calculate the grand total:

   `Grand Total = Discounted Amount + GST`

## 8. How to Use

1. Launch the application.
2. Enter the customer's name and mobile number.
3. Enter the required quantities for the grocery products.
4. Click **Generate** to generate the bill.
5. Click **Total** to calculate the subtotal.
6. Click **Discount** to calculate the discount, GST, and grand total.
7. Click **Save** to store the bill in a text file.
8. Click **New** to start a fresh transaction.
9. Click **Exit** to close the application.

## 9. Python Concepts Implemented

- GUI development using Tkinter.
- Functions and modular programming.
- Global variables.
- Lists and iteration.
- Arithmetic operations.
- String formatting.
- File handling.
- Random number generation.
- Date and time handling.
- Event-driven programming using button commands.

## 10. Future Enhancements

- Add a product management system.
- Allow users to modify product prices.
- Store customer and transaction details in a database.
- Generate downloadable PDF invoices.
- Add inventory and stock management.
- Implement a login system for administrators.
- Add input validation and error handling.

## 11. Conclusion

The ABC Supermarket Billing System demonstrates how Python and Tkinter can be used to develop a simple desktop-based billing application. It reduces manual calculations, organizes customer billing information, and provides a convenient interface for generating grocery invoices.

---

**Project:** ABC Supermarket Billing System  
**Language:** Python  
**Interface:** Tkinter GUI  
**Application Type:** Desktop Application