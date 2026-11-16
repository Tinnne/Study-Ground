# Write Clean Functions

## Bad function example

```python
def printDisc(price, discount):
    print("Calculation discount")
    price = price - price*discount/100
    print(price)
```

Whats wrong with it:

- naming convention
- print function inside a function
- using parameter as variable
- unclear naming
- no docstring

# Lets Fix It

## Write function name in lowercase with underscore

```python
def print_disc():
    return
```

## Write clear function name without abreviations

```python
def calculate_discount():
    return
```

## Parameter name should describe the value

```python
def calculate_discount(price, rate):
return
```

## Use docstring

```python
def calculate_discount(price, rate):
    """Calculate the final price after applying discount"""
    return
```

## Avoid using print inside a function

```python
def calculate_discount(price, rate):
    """Calculate the final price after applying discount"""
    price = price * (100 - rate)
    return price
```

## Do not use parameter as variable, but use local variable

```python
def calculate_discount(price, rate):
    """Calculate the final price after applying discount"""
    final_price = price * (100 - rate)
    return final_price
```

## We can write one line expression into the return

```python
def calculate_discount(price, rate):
    """Calculate the final price after applying discount"""
    return price * (100 - rate)
```

# Use data type hints

```python
def calculate_discount(price: float, rate: float)-> float:
    """Calculate the final price after applying discount"""
    return price \* (100 - rate)
```

# Describe args and returns in docstring

```python
def calculate_discount(price: float, rate: float) -> float:
    """
    Calculate the final price after applying a discount
    Args:
        price (float): Original Product Price
        rate (float): Discount Rate as number (0-100)
    Returns:
        final_price (float): Final Price after applying discount
    """
    final_price = price\*(100-rate)
    return final_price

print(calculate_discount(2314, 24))
```

\
\
Based on: https://www.youtube.com/watch?v=QipWozUPnOU
