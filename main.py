'''
@Author Ashray Bastola
'''
import read
import operation
import write

# This is the main file that controls the SpeedzWear Shoe System.

def main():
    """
    Run the main menu for the SpeedzWear Shoe System.

    Based on the user's choice, it calls the appropriate function
    from the `operation` module and updates product data using
    the `write` module. Data is read at the start of each action
    from the `read` module to ensure the latest inventory is used.

    Args:
        None

    Returns:
        None: This function does not return a value. It controls 
        the program flow and updates the inventory as needed.
    """
    while True:
        print("\n------------ Welcome to the SpeedzWear Shoe System -------------")
        print("Which option do you want to choose?")
        print("1. To display the products")
        print("2. To add new product to the shop")
        print("3. To add stock to existing product")
        print("4. To sell product")
        print("5. To exit from my store system")
        print("-----------------------------------")

        while True:
            user_input = input("\nEnter the option (1-5): \n").strip()
            if user_input in ['1', '2', '3', '4', '5']:
                break
            else:
                print("Please enter a number between 1 and 5.")

        # Read data from the file
        data = read.read_file()

        if user_input == '1':
            operation.display_products(data)
        elif user_input == '2':
            data = operation.add_new_product(data)
            write.write_data(data)
        elif user_input == '3':
            data = operation.restock_product(data)
            write.write_data(data)
        elif user_input == '4':
            data = operation.sell_product(data)
            write.write_data(data)
        elif user_input == '5':
            print("Thank you for using SpeedzWear Shoe System!")
            break


main()
