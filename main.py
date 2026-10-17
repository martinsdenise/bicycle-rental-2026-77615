#DENISE CRISTIANE PINHEIRO MARTINS 
#STUDENT ID: 77615 
#PROGGRAMING 
#CA1 - 17/10/2026

print("MAIN.PY IS RUNNING")

from bicycle import Bicycle 

def main():
    #Create four bicycles using different constructors. 
    print("BICYCLE RENTAL SYSTEM")
    print("-" * 40)
    
    bicycles = [
        Bicycle("B001", "Mountain Bike", 10),
        Bicycle("B002", "Road Bike", 15),
        Bicycle.from_string("B003, City Bike, 8"),
        Bicycle.from_dict({
            "id": "B004",
            "name": "Electric Bike",
            "price": 20
        })
    ]
    
    #Display all bicycles.
    for bicycle in bicycles:
        print(bicycle)
        
    #Demonstrate a successful rental.
    print("\nSuccessful rental:")
    bicycles[0].borrow()
    print(f"{bicycles[0].name} rented successfully.")
    
    #Demonstrate an unsuccessful rental.
    print("\nTrying to rent the same bicycle again:")
    try:
        bicycles[0].borrow()
    except ValueError as error:
        print(f"Error: {error}")
        
    #Calculate the rental cost. 
    print("\nRental cost for 3 hours:")
    cost = bicycles[0].calculate_rental_cost(3)
    print(f"Total cost: €{cost:.2f}")
    
    #Demonstrate a successful return. 
    print("\nReturning the bicycle:")
    bicycles[0].return_item()
    print(f"{bicycles[0].name} returned successfully.")
    
    #Update a bicycle's price.
    print("\nUpdating the road bike price:")
    bicycles[1].set_price(18)
    print(bicycles[1])
    
    #Demonstrate an unsuccessful return.
    print("\nTrying to return a bicycle that is not rented:")
    try:
        bicycles[2].return_item()
    except ValueError as error:
        print(f"Error: {error}")
        
    print("\nFinal bicycle status:")
    for bicycle in bicycles:
        print(bicycle)
        
        
if __name__ == "__main__":
    main()