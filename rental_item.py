from abc import ABC, abstractmethod

class RentalItem(ABC):
    """Abstract base class for items that can be rented"""

    @abstractmethod 
    def borrow(self):
        """Rent the item."""
        raise NotImplementedError 
        
    @abstractmethod 
    def return_item(self):
        """Return the item."""
        raise NotImplementedError
        
    @abstractmethod
    def calculate_rental_cost(self, hours):
        """Calculate the rental cost."""
        raise NotImplementedError
        