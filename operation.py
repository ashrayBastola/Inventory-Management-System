'''
@Author Ashray Bastola
'''
import write

# This file contains the operations that work with product data

def display_products(data):
    """
    Display all products in a formatted table.

    Args:
        data (list): A list of products, where each product is represented as
            [name (str), brand (str), quantity (int), price (int), origin (str)].

    Returns:
        None: This function does not return a value. The products 
        are displayed in a tabular format on the console.
    """
    if not data:
        print("No products available in inventory!")
        return
    print("\n--------- Available Products ----------")
    print("ID | Name | Brand | Qty | Price | Origin")
    print("----------------------------------")
    for i in range(len(data)):
        each = data[i]
        print("{} | {} | {} | {} | {} | {}".format(i+1, each[0], each[1], each[2], each[3], each[4]))
    print("-----------------------------------")


#this is the function to add new products
def add_new_product(data):
    """
    Add new products to the shop inventory.

    Args:
        data (list): A list of existing products, where each product is represented as
            [name (str), brand (str), quantity (int), price (int), origin (str)].

    Returns:
        list: The updated product list including the newly added products.
    """
    invoice_details = []
    while True:
        while True:
            name = input("Enter the product name: ").strip()
            if name and len(name) >= 2 and name.replace(" ", "").isalnum():
                break
            print("Invalid ,Please enter a correct product name.")

        while True:
            brand = input("Enter the brand name: ").strip()
            if brand:
                break
            print("Invalid ,Please enter a correct brand name.")

        while True:
            qty_str = input("Enter the quantity: ").strip()
            if qty_str.isdigit() and int(qty_str) > 0:
                qty = int(qty_str)
                break
            print("Invalid error , please write quantity in a correct order")

        while True:
            price_str = input("Enter the price: ").strip()
            if price_str.isdigit() and int(price_str) > 0:
                price = int(price_str)
                break
            print("Invalid, Enter a correct price.")

        while True:
            origin = input("Enter the origin (Domestic/International): ").strip().lower()
            if origin in ["domestic", "international"]:
                origin = origin.capitalize()
                break
            print("Invalid, please enter a correct origin.")

        new_list = [name, brand, qty, price, origin]
        data.append(new_list)
        invoice_details.append([name, qty, price, origin])

        while True:
            yes_no = input("Do you want to add another product? (yes/no): ").strip().lower()
            if yes_no in ["yes"]:
                break
            if yes_no in ["no"]:
                yes_no = None
                break
            print("Please answer 'yes' or 'no' ")

        if yes_no is None:
            break

    if invoice_details:
        try:
            write.invoice_of_add_new_product(invoice_details)
        except:
            print("Please write in a correct order")

    return data

#this is the function for restocking products
def restock_product(data):
    """
    Restock existing products in the inventory.

    Args:
        data (list): A list of existing products, where each product is represented as
            [name (str), brand (str), quantity (int), price (int), origin (str)].

    Returns:
        list: The updated product list with restocked quantities.
    """
    if not data:
        print("No products available to restock!")
        return data

    invoice_details = []
    while True:
        display_products(data)
        while True:
            choice_str = input("Enter product ID to restock: ").strip()
            if choice_str.isdigit():
                choice = int(choice_str) - 1
                if 0 <= choice < len(data):
                    break
            print("Please enter the correct ID number (1-{}).".format(len(data)))

        name, brand, current_qty, price, origin = data[choice]

        while True:
            qty_str = input("Enter quantity to add: ").strip()
            if qty_str.isdigit():
                qty = int(qty_str)
                break
            print("Invalid error , please write quantity in a correct order")

        while True:
            origin_input = input("Is the origin Domestic? (yes/no, enter to keep '{}'): ".format(origin)).strip().lower()
            if origin_input == "":
                restock_origin = origin
                break
            if origin_input in ["yes", "y"]:
                restock_origin = "Domestic"
                break
            if origin_input in ["no", "n"]:
                restock_origin = "International"
                break
            print("Please answer 'yes' or 'no' ")

        updated_product = [name, brand, current_qty + qty, price, restock_origin]
        data[choice] = updated_product
        invoice_details.append([name, qty, price, restock_origin])

        while True:
            yes_no = input("Do you want to restock another product? (yes/no): ").strip().lower()
            if yes_no in ["yes", "y"]:
                break
            if yes_no in ["no", "n"]:
                yes_no = None
                break
            print("Please answer 'yes' or 'no' ")

        if yes_no is None:
            break

    if invoice_details:
        try:
            write.invoice_of_restock(invoice_details)
        except:
            print("Please write in a correct order")

    return data

#this is the function to sell products
def sell_product(data):
    """
    Sell products to customers and update inventory.

    Args:
        data (list): A list of existing products, where each product is represented as
            [name (str), brand (str), quantity (int), price (int), origin (str)].

    Returns:
        list: The updated product list with reduced quantities after the sale.
    """
    if not data:
        print("No products available to sell!")
        return data

    invoice_details = []
    while True:
        display_products(data)
        while True:
            choice_str = input("Enter product ID to sell: ").strip()
            if choice_str.isdigit():
                choice = int(choice_str) - 1
                if 0 <= choice < len(data):
                    break
            print("Please enter the correct ID number (1-{}):".format(len(data)))

        name, brand, current_qty, price, origin = data[choice]
        if current_qty == 0:
            while True:
                cont = input("This product is out of stock! Do you want to sell another product? (yes/no): ").strip().lower()
                if cont in ["yes", "y"]:
                    break
                if cont in ["no", "n"]:
                    cont = None
                    break
                print("Invalid input. Please answer 'yes' or 'no'.")
            if cont is None:
                break
            else:
                continue
        while True:
            qty_str = input("Enter quantity to sell: ").strip()
            if qty_str.isdigit():
                qty = int(qty_str)
                if 0 < qty <= current_qty:
                    break
            print("Invalid error , please write quantity in a correct order")

        updated_product = [name, brand, current_qty - qty, price, origin]
        data[choice] = updated_product
        invoice_details.append([name, qty, price, origin])
        print("Successfully sold! Remaining quantity: {}".format(data[choice][2]))

        while True:
            cont = input("Do you want to sell another product? (yes/no): ").strip().lower()
            if cont in ["yes", "y"]:
                break
            if cont in ["no", "n"]:
                cont = None
                break
            print("Please answer 'yes' or 'no' .")

        if cont is None:
            break

    if invoice_details:
        try:
            write.invoice_of_sale(invoice_details)
        except:
            print("Please write in a correct order")

    return data
