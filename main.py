from pyscript import document, display

#String Data Type 
restaurant_name = "The Four Leaf Clover"
owner = "Evan O'Nygard"

#Int Data Type
year_since = 1916

# FLoat Data Type 
tax_rate = 0.09

#Float Data Type 
delivery = True 
dine_in = True
TakeOut = True

#List Data Type
product_name = [
    "Irish Stew", "Shepherd’s Pie", "Boxty", "Fish and Chips", "Full Irish Breakfast",
    "Bangers and Mash", "Colcannon", "Guinness Beef Pie", "Irish Soda Bread", "Seafood Chowder",
    "Black Pudding", "Coddle", "Smoked Salmon on Brown Bread", "Corned Beef Sandwich", "Potato Leek Soup",
    "Guinness Draught (Pint)", "Irish Coffee", "Baileys on the Rocks", "Smithwick’s Ale", "Still Water"
]

#Tuple Data Type
business_hours = ("10:00AM", "2:00AM")

#Dictionary Data Type
menu = {
    "Irish Stew": 14.50,
    "Shepherd’s Pie": 13.00,
    "Boxty": 11.00,
    "Fish and Chips": 12.50,
    "Full Irish Breakfast": 15.00,
    "Bangers and Mash": 12.00,
    "Colcannon": 9.50,
    "Guinness Beef Pie": 13.50,
    "Irish Soda Bread": 4.50,
    "Seafood Chowder": 14.00,
    "Black Pudding": 8.00,
    "Coddle": 11.50,
    "Smoked Salmon on Brown Bread": 12.00,
    "Corned Beef Sandwich": 10.50,
    "Potato Leek Soup": 8.50,
    "Guinness Draught (Pint)": 6.00,
    "Irish Coffee": 7.50,
    "Baileys on the Rocks": 6.50,
    "Smithwick’s Ale": 5.50,
    "Still Water": 2.00
}

#Se Data Type 
common_allergens = {"dairy", "gluten", "shellfish", "egg"}

display(restaurant_name, target="name1")
display(f"Owner: {owner}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target ="heading1")

display(product_name[0], target="prod1")
display(f"€{menu[product_name[0]]:.2f}", target="price1")

display(product_name[1], target="prod2")
display(f"€{menu[product_name[1]]:.2f}", target="price2")

display(product_name[2], target="prod3")
display(f"€{menu[product_name[2]]:.2f}", target="price3")

display(product_name[3], target="prod4")
display(f"€{menu[product_name[3]]:.2f}", target="price4")

display(product_name[4], target="prod5")
display(f"€{menu[product_name[4]]:.2f}", target="price5")

display(product_name[5], target="prod6")
display(f"€{menu[product_name[5]]:.2f}", target="price6")

display(product_name[6], target="prod7")
display(f"€{menu[product_name[6]]:.2f}", target="price7")

display(product_name[7], target="prod8")
display(f"€{menu[product_name[7]]:.2f}", target="price8")

display(product_name[8], target="prod9")
display(f"€{menu[product_name[8]]:.2f}", target="price9")

display(product_name[9], target="prod10")
display(f"€{menu[product_name[9]]:.2f}", target="price10")

display(product_name[10], target="prod11")
display(f"€{menu[product_name[10]]:.2f}", target="price11")

display(product_name[11], target="prod12")
display(f"€{menu[product_name[11]]:.2f}", target="price12")

display(product_name[12], target="prod13")
display(f"€{menu[product_name[12]]:.2f}", target="price13")

display(product_name[13], target="prod14")
display(f"€{menu[product_name[13]]:.2f}", target="price14")

display(product_name[14], target="prod15")
display(f"€{menu[product_name[14]]:.2f}", target="price15")

display(product_name[15], target="prod16")
display(f"€{menu[product_name[15]]:.2f}", target="price16")

display(product_name[16], target="prod17")
display(f"€{menu[product_name[16]]:.2f}", target="price17")

display(product_name[17], target="prod18")
display(f"€{menu[product_name[17]]:.2f}", target="price18")

display(product_name[18], target="prod19")
display(f"€{menu[product_name[18]]:.2f}", target="price19")

display(product_name[19], target="prod20")
display(f"€{menu[product_name[19]]:.2f}", target="price20")
