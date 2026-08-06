def printDisc(price, discount):
    print("Calculation discount")
    price = price - price * discount / 100
    print(price)


# print_disc(100, 20)


# always write function name in lowercase with underscore
def print_disc():
    return


# always write clear function name without abreviations
def calculate_discount_1():
    return


# parameter name should describe the value
def calculate_discount_2(price, rate):
    return


# Use docstring
def calculate_discount_3(price, rate):
    """
    Calculate the final price after applying discount
    """
    return


# avoid using print inside a function
def calculate_discount_4(price, rate):
    """
    Calculate the final price after applying discount
    """
    price = price * (100 - rate)
    return price


# do not use parameter, but use local variable
def calculate_discount_5(price, rate):
    """
    Calculate the final price after applying discount
    """
    final_price = price * (100 - rate)
    return final_price


# U can write one line expression into the return
def calculate_discount_6(price, rate):
    """Calculate the final price after applying discount"""
    return price * (100 - rate)


# use data type hints
def calculate_discount_7(price: float, rate: float) -> float:
    """Calculate the final price after applying discount"""
    return price * (100 - rate)


# describe args and returns in docstring
def calculate_discount(price: float, rate: float) -> float:
    """
    Calculate the final price after applying a discount
    Args:
        price (float): Original Product Price
        rate (float): Discount Rate as number (0-100)
    Returns:
        final_price (float): Final price after applying discount
    """
    final_price = price * (100 - rate)
    return final_price


print(calculate_discount(2314, 24))
