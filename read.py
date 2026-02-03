# This function reads the shoe data from the file named "shoes.txt"
"""
@Author Ashray Bastola
"""

def read_file():
    file_path = "shoes.txt"
    try:
        with open(file_path, "r") as file:
            data = file.readlines()
            new_list = []
            for each in data:
                each_data = each.strip().split(",")


                name = each_data[0]
                brand = each_data[1]
                quantity = int(each_data[2])
                price = int(each_data[3])
                origin = each_data[4]

     
                product = [name, brand, quantity, price, origin]
                new_list.append(product)

            return new_list

    except FileNotFoundError:
        print("Error: shoes.txt file not found!")
        print("Creating a new empty inventory file...")
        with open(file_path, "w") as file:
            pass
        return []
