import math 
from rental_item import RentalItem

class Bicycle(RentalItem):
    """Represents a bicycle available for hourly rental."""
    
    def __init__(self, bicycle_id, name, price):
        #Validate the bicycle ID.
        if not isinstance(bicycle_id, str) or not bicycle_id.strip():
            raise ValueError("Bicycle ID must be a non-empty string.")
        
        # Validate the bicycle name.
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Bicycle name must be a non-empty string.")
        
        self.bicycle_id = bicycle_id.strip()
        self.name = name.strip()
        self.set_price(price)
        self.available = True 
        
    @property
    def price(self):
        """Return the hourly rental price."""
        return self._price
        
    def set_price (self, price):
        """Set a valid hourly rental price."""
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("Price must be finite.")
            
        if not math.isfinite(price):
            raise ValueError("Price must be finite.")
            
        if price <=0:
            raise ValueError("Price must be greater than zero.")
            
        self._price = float(price)
            
    def borrow(self):
        """Rent the bicycle if it is available."""
        if not self.available:
            raise ValueError("Bicycle is already rented.")
            
        self.available = False 
            
    def return_item(self):
        """Return the bicycle if it is currently rented."""
        if self.available:
            raise ValueError("Bicycle is not currently rented.")
            
        self.available = True 
            
    def calculate_rental_cost(self, hours):
        """Calculate the rental cost for a positive number of hours."""
        if isinstance(hours, bool) or not isinstance(hours, (int, float)):
            raise TypeError("Hours must be a number.")
            
        if not math.isfinite(hours):
            raise ValueError("Hours must be finite.")
            
        if hours <= 0:
            raise ValueError("Hours must be greater than zero.")
            
        return round(self.price * hours, 2)
        
    @classmethod
    def from_string(cls, data):
        """Create a bicycle from 'ID, name, price'."""
        if not isinstance(data, str):
            raise TypeError("Data must be a string.")
        
        parts = data.split(",")
        
        if len(parts) != 3:
            raise ValueError("Use the format: ID, name, price.")
        bicycle_id, name, price = (part.strip() for part in parts)
        
        try:
            price = float(price)
        except ValueError as error:
            raise ValueError("Price must be numeric.") from error
        
        return cls(bicycle_id, name, price)
    
    @classmethod
    def from_dict(cls, data):
        """Create a bicycle from a dictionary."""
        if not isinstance(data, dict):
            raise TypeError("Data must be a dictionary.")
        
        try:
            return cls(data["id"], data["name"], data["price"])
        except KeyError as error:
            raise ValueError(
                f"Missing required field: {error.args[0]}"
            ) from error
            
    def __str__(self):
        """Return a readable description of the bicycle."""
        status = "Available" if self.available else "Rented"
        
        return (
            f"{self.bicycle_id}: {self.name} - "
            f"€{self.price:.2f}/hour - {status}"
        )