# Maximum Operating Depth Calculator v1.1
 
# Maximum Operating Depth (MOD): Max depth you can safely breathe a given Nitrox mix without exceeding PO2 limit.
# Partial Pressure of Oxygen (PO2): Amount of oxygen pressure you are breathing at depth. PO2 rises with depth.
# Equivalent Air Depth (EAD): Compares how much nitrogen you are absorbing when diving with Nitrox versus plain air.
# Atmospheres Absolute (ATA): Ambient pressure at a given depth.
 
# PO2 = FO2 * ATA
# ATA = (D / 33) + 1
# MOD = ((PO2 / FO2) - 1) * 33
# FO2 = PO2 / ATA
# EAD = ((FN2 * (D + 33)) / 0.79) - 33
 
po2 = 1.4
while True:
    try:
        fo2 = int(input("Enter the Percent of Oxygen (FO2): "))
        if 21 <= fo2 <= 40:
            break
        print("\nNumber must be between 21 and 40.\n")
    except ValueError:
        print("\nValue must be an integer.\n")
 
fo2 = fo2 / 100
 
mod_feet = round(((po2 / fo2) - 1) * 33, 1)
mod_meters = round(((po2 / fo2) - 1) * 10, 1)
 
fn2 = 1 - fo2
 
ead_feet = round(((fn2 * (mod_feet + 33)) / 0.79) - 33, 1)
ead_meters = round(((fn2 * (mod_meters + 10)) / 0.79) - 10, 1)
 
print("\n")
print(f"PO2 = {po2}")
print(f"FO2 = {int(fo2 * 100)}%")
print(f"MOD = {mod_feet} feet / {mod_meters} meters")
print(f"EAD = {ead_feet} feet / {ead_meters} meters")
print("\n")
