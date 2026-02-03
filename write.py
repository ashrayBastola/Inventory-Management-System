'''
@Author Ashray Bastola
'''
import datetime

def unique_file_name():
    """
    This function makes a unique name for invoice files.

    It uses the current date and time to create a special name.
    Example: "2025-8-26__19-45-30-123456"
    This ensures no two invoice files will have the same name.

    Args:
        None

    Returns:
        str: A unique string that can be used as a filename.
    """
    c_time = datetime.datetime.now()
    current_year = c_time.year
    current_month = c_time.month
    current_day = c_time.day
    current_hour = c_time.hour
    current_minute = c_time.minute
    current_second = c_time.second
    current_micro = c_time.microsecond
    current_time = "{}-{}-{}__{}-{}-{}-{}".format(
        current_year,
        current_month,
        current_day,
        current_hour,
        current_minute,
        current_second,
        current_micro,
    )
    return current_time


def write_data(data):
    """
    This function saves all product data to the shoes.txt file.

    Args:
        data (list): A list of products, where each product is represented as
            [name (str), brand (str), quantity (int), price (int), origin (str)].

    Returns:
        None: This function does not return a value. The data is written to the file.
    """
    with open("shoes.txt", "w") as file:
        for each in data:
            file.write("{},{},{},{},{}\n".format(each[0], each[1], each[2], each[3], each[4]))


def invoice_of_add_new_product(invoice_details):
    """
    This function makes a purchase invoice for new products.

    Args:
        invoice_details (list): A list of products, where each 
            product is represented as [name (str), quantity (int), 
            price (int), origin (str)].

    Returns:
        None: This function does not return a value. The invoice 
        is saved as a text file and a confirmation message is printed.
    """
    while True:
        vendor_name = input("Enter the vendor name: ").strip()
        if vendor_name != "":
            break
        print("invalid,please enter a correct name")

    total_amt = sum(each[1] * each[2] for each in invoice_details)
    total_qty = sum(each[1] for each in invoice_details)
    vat_amt = total_amt * 13 / 100
    grand_total = total_amt + vat_amt
    file_name = "purchase_" + unique_file_name() + ".txt"

    with open(file_name, "w") as file:
        file.write("------ PURCHASE INVOICE ------\n")
        file.write("Vendor name: {}\n".format(vendor_name))
        file.write("=" * 60 + "\n")
        file.write("Name  | Qty  | Price | Total| Origin\n")
        file.write("------------------\n")
        for each in invoice_details:
            file.write("{}   |   {}   |   {}   |   {}   |   {}\n".format(
                each[0], each[1], each[2], each[1] * each[2], each[3]))
        file.write("--------------------------\n")
        file.write("Total amount: Rs. {}\n".format(total_amt))
        file.write("VAT (13%): Rs. {}\n".format(vat_amt))
        file.write("Grand Total: Rs. {}\n".format(grand_total))
        file.write("Total Quantity: {}\n".format(total_qty))
        file.write("------------------------\n")
        file.write("Thank you for your business!\n")

    print("Purchase invoice generated: {}".format(file_name))


def invoice_of_sale(invoice_details):
    """
    This function makes a sales invoice for sold products.

    Args:
        invoice_details (list): A list of products, where each 
            product is represented as [name (str), quantity (int), 
            price (int), origin (str)].

    Returns:
        None: This function does not return a value. The invoice 
        is saved as a text file and a confirmation message is printed.
    """
    while True:
        customer_name = input("Enter the customer name: ").strip()
        if customer_name != "":
            break
        print("invalid,please enter a correct name")

    total_amt = sum(each[1] * each[2] for each in invoice_details)
    discount_amt = 0

    for each in invoice_details:
        qty, price, origin = each[1], each[2], each[3]
        item_total = qty * price
        if qty > 10 and origin.lower() == "domestic":
            discount_amt += item_total * 0.07
        elif qty > 10:
            discount_amt += item_total * 0.05

    total_after_discount = total_amt - discount_amt
    vat_amt = total_after_discount * 13 / 100
    grand_total = total_after_discount + vat_amt
    total_qty = sum(each[1] for each in invoice_details)

    file_name = "sale_" + unique_file_name() + ".txt"

    with open(file_name, "w") as file:
        file.write("------ SALES INVOICE ------\n")
        file.write("Customer name: {}\n".format(customer_name))
        file.write("---------------------------------\n")
        file.write("Name  | Qty  | Price | Total| Origin\n")
        file.write("----------------------------------\n")
        for each in invoice_details:
            file.write("{}   |   {}   |   {}   |   {}   |   {}\n".format(
                each[0], each[1], each[2], each[1] * each[2], each[3]))
        file.write("----------------------------------\n")
        file.write("Subtotal: Rs. {}\n".format(total_amt))
        if discount_amt > 0:
            file.write("Discount: Rs. {}\n".format(discount_amt))
        file.write("After Discount: Rs. {}\n".format(total_after_discount))
        file.write("VAT (13%): Rs. {}\n".format(vat_amt))
        file.write("Grand Total: Rs. {}\n".format(grand_total))
        file.write("Total Quantity: {}\n".format(total_qty))
        file.write("----------------------------------\n")
        file.write("Thank you for shopping with SpeedzWear!\n")

    print("Sales invoice generated: {}".format(file_name))


def invoice_of_restock(invoice_details):
    """
    This function makes a restock invoice for existing products.

    Args:
        invoice_details (list): A list of products, where each 
            product is represented as [name (str), quantity (int), 
            price (int), origin (str)].

    Returns:
        None: This function does not return a value. The invoice 
        is saved as a text file and a confirmation message is printed.
    """
    while True:
        vendor_name = input("Enter the vendor name: ").strip()
        if vendor_name !="" :
            break
        print("invalid,please enter a correct name")

    total_amt = sum(each[1] * each[2] for each in invoice_details)
    vat_amt = total_amt * 13 / 100
    grand_total = total_amt + vat_amt
    total_qty = sum(each[1] for each in invoice_details)
    file_name = "restock_" + unique_file_name() + ".txt"

    with open(file_name, "w") as file:
        file.write("------ RESTOCK INVOICE ------\n")
        file.write("Vendor name: {}\n".format(vendor_name))
        file.write("----------------------------------\n")
        file.write("Name  | Qty  | Price | Total | Origin\n")
        file.write("----------------------------------\n")
        for each in invoice_details:
            file.write("{}   |   {}   |   {}   |   {}   |   {}\n".format(
                each[0], each[1], each[2], each[1] * each[2], each[3]))
        file.write("--------------------\n")
        file.write("Subtotal: Rs. {}\n".format(total_amt))
        file.write("VAT (13%): Rs. {}\n".format(vat_amt))
        file.write("Grand Total: Rs. {}\n".format(grand_total))
        file.write("Total Quantity: {}\n".format(total_qty))
        file.write("Thank you for your business!\n")

    print("Restock invoice generated: {}".format(file_name))
