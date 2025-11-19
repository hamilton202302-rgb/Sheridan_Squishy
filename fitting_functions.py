def linear(m, x, b):
    return m*x+b
def slope_units(x_unit, y_unit):
    return str(y_unit) + "/" + str(x_unit)
def print_equation(m, b, y_unit, x_unit):
    print("y = ", round(b,2), y_unit + "/" + x_unit, "x +", round(m,2), y_unit)
