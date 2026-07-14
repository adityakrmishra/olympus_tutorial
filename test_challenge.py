import unittest
from challenge import add_item_to_cart

class TestShoppingCart(unittest.TestCase):
    def test_add_item_to_cart(self):
        # Alice adds an apple
        alice_cart = add_item_to_cart("apple")
        self.assertEqual(alice_cart, ["apple"])
        
        # Bob adds a banana to a new cart
        bob_cart = add_item_to_cart("banana")
        self.assertEqual(bob_cart, ["banana"]) # This will fail due to mutable default arg

if __name__ == '__main__':
    unittest.main()
