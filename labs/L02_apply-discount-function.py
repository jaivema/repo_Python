# pylint: disable=all

def apply_discount(price, discount):
    """Calcula el precio final de un artículo después de aplicar un descuento porcentual.
    Por ejemplo: 
      Si el precio de un artículo es 50 y se aplica un descuento de 20, el monto del descuento es 10 y el precio final es 40.

    Args:
        price (float): El precio original.
        discount (float): El descuento a aplicar, expresado como un número entre 0 y 100.

    Returns:
        float: El precio después de aplicar el descuento.
    """
    if not isinstance(price, (int, float)):
        return "The price should be a number"
    
    if not isinstance(discount, (int, float)):
        return "The discount should be a number"
        
    if price <= 0:
        return "The price should be greater than 0"
        
    if discount < 0 or discount > 100:
        return "The discount should be between 0 and 100"
    

    return price - (price * discount / 100)

price = 74.5
discount = 20.0

# Resultado esperado 59.6
print(apply_discount(price, discount))