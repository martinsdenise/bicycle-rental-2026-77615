import math
import unittest

from bicycle import Bicycle
from rental_item import RentalItem

class TestBicycle(unittest.TestCase):
    
    def setUp(self):
        """Create a fresh bicycle for each test."""
        self.bike = Bicycle ("B001", "Mountain Bike", 10)
        
    #Basic attributes and validation
    
    def test_new_bicycle_is_available(self):
        self.assertTrue(self.bike.available)
        
    def test_id_and_name_are_trimmed(self):
        bike = Bicycle(" B002 ", "City Bike ", 8)
        self.assertEqual(bike.bicycle_id, "B002")
        self.assertEqual(bike.name, "City Bike")
        
    def test_empty_id_is_rejected(self):
        with self.assertRaises(ValueError):
            Bicycle(" ", "Bike", 10)
            
    def test_empty_name_is_rejected(self):
        with self.assertRaises(ValueError):
            Bicycle("B002", " ", 10)
                
    def test_non_numeric_price_is_rejected(self):
        with self.assertRaises(TypeError):
            Bicycle("B002", "Bike", "ten")
                
    def test_boolean_price_is_rejected(self):
        with self.assertRaises(TypeError):
            Bicycle("B002", "Bike", True)
                
    def test_zero_price_is_rejected(self):
        with self.assertRaises(ValueError):
            Bicycle("B002", "Bike", 0)
                
    def test_negative_price_is_rejected(self):
        with self.assertRaises(ValueError):
            Bicycle("B002", "Bike", -5)
                
    def test_infinite_price_is_rejected(self):
        with self.assertRaises(ValueError):
            Bicycle("B002", "Bike", math.inf)
                
    def test_nan_price_is_rejected(self):
        with self.assertRaises(ValueError):
            Bicycle("B002", "Bike", math.nan)
                
    #Borrowing and returning
        
    def test_borrow_changes_availability(self):
        self.bike.borrow()
        self.assertFalse(self.bike.available)
            
    def test_borrowing_twice_is_rejected(self):
        self.bike.borrow()
            
        with self.assertRaises(ValueError):
            self.bike.borrow()
                
    def test_return_changes_availability(self):
        self.bike.borrow()
        self.bike.return_item()
        self.assertTrue(self.bike.available)
            
    def test_returning_available_bicycle_is_rejected(self):
        with self.assertRaises(ValueError):
            self.bike.return_item()
                
    #Rental cost calculations 
        
    def test_rental_cost_is_calculated(self):
        self.assertEqual(self.bike.calculate_rental_cost(3), 30.0)
            
    def test_fractional_hours_are_supported(self):
        self.assertEqual(self.bike.calculate_rental_cost(2.5), 25.0)
            
    def test_zero_hours_are_rejected(self):
        with self.assertRaises(ValueError):
            self.bike.calculate_rental_cost(0)
                
    def test_negative_hours_are_rejected(self):
        with self.assertRaises(ValueError):
            self.bike.calculate_rental_cost(-1)
                
    def test_non_numeric_hours_are_rejected(self):
        with self.assertRaises(TypeError):
            self.bike.calculate_rental_cost("two")
                
    def test_boolean_hours_are_rejected(self):
        with self.assertRaises(TypeError):
            self.bike.calculate_rental_cost(True)
                
    def test_non_finite_hours_are_rejected(self):
        for hours in (math.inf, math.nan):
            with self.subTest(hours=hours):
                with self.assertRaises(ValueError):
                    self.bike.calculate_rental_cost(hours)
                        
    #Price management
        
    def test_price_can_be_updated(self):
        self.bike.set_price(12.5)
        self.assertEqual(self.bike.price, 12.5)
            
    def test_invalid_price_update_does_not_change_price(self):
        with self.assertRaises(ValueError):
            self.bike.set_price(-5)
                
        self.assertEqual(self.bike.price, 10.0)
            
    #Alternative constructors
        
    def test_from_string_constructor(self):
        bike = Bicycle.from_string("B002, Road Bike, 15")
            
        self.assertEqual(bike.bicycle_id, "B002")
        self.assertEqual(bike.name, "Road Bike")
        self.assertEqual(bike.price, 15.0)
            
    def test_from_string_rejects_wrong_format(self):
        with self.assertRaises(ValueError):
            Bicycle.from_string("B002, Road Bike")
                
    def test_from_string_rejects_non_numeric_price(self):
        with self.assertRaises(ValueError):
            Bicycle.from_string("B002, Road Bike, expensive")
                
    def test_from_dict_constructor(self):
        bike = Bicycle.from_dict({
            "id": "B003",
            "name": "City Bike",
            "price": 8
        })
            
        self.assertEqual(bike.bicycle_id, "B003")
        self.assertEqual(bike.name, "City Bike")
        self.assertEqual(bike.price, 8.0)
            
    def test_from_dict_rejects_missing_field(self):
        with self.assertRaises(ValueError):
            Bicycle.from_dict({
                "id": "B003",
                "name": "City Bike"
            })
                
    #Object-oriented design and display
        
    def test_bicycle_inherits_rental_item(self):
        self.assertIsInstance(self.bike, RentalItem)
            
    def test_string_representation_shows_status(self):
        self.assertIn("Available", str(self.bike))
            
        self.bike.borrow()
            
        self.assertIn("Rented", str(self.bike))
            
if __name__ == "__main__":
    unittest.main()