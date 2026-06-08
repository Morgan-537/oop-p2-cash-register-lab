#!/usr/bin/env python3

# lib/cash_register.py
# ─────────────────────────────────────────────
# CashRegister Class — OOP Part 2 Lab
# ─────────────────────────────────────────────

class CashRegister:
    """
    Simulates a cash register for an e-commerce site.

    Attributes:
        discount (int)              : Percentage discount (0-100). Default 0.
        total (float)               : Running total of all items added.
        items (list)                : List of all item names added.
        previous_transactions (list): History of all transactions.
    """

    def __init__(self, discount=0):
        """
        Constructor — initializes the cash register.

        Args:
            discount (int): Optional percentage discount. Defaults to 0.
        """
        self.discount = discount        # uses property setter below
        self.total = 0                  # running total starts at 0
        self.items = []                 # empty list of items
        self.previous_transactions = [] # empty list of transactions

    # ── PROPERTY: discount ────────────────────
    @property
    def discount(self):
        """Getter — returns the discount value."""
        return self._discount

    @discount.setter
    def discount(self, discount):
        """
        Setter — validates that discount is an integer
        between 0 and 100 inclusive.
        """
        if not isinstance(discount, int):
            print("Not valid discount")
        elif discount < 0 or discount > 100:
            print("Not valid discount")
        else:
            self._discount = discount

    # ── METHOD: add_item() ────────────────────
    def add_item(self, item, price, quantity=1):
        """
        Adds an item to the register.

        Args:
            item     (str)   : The name of the item.
            price    (float) : The price of a single item.
            quantity (int)   : How many of the item. Defaults to 1.
        """
        # Add price * quantity to the running total
        self.total += price * quantity

        # Add the item name once per quantity
        # e.g. 3 eggs → ["eggs", "eggs", "eggs"]
        for _ in range(quantity):
            self.items.append(item)

        # Save this transaction to history
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity
        })

    # ── METHOD: apply_discount() ──────────────
    def apply_discount(self):
        """
        Applies the discount percentage to the total.
        Prints a success message or an error if no discount exists.
        """
        if self.discount == 0:
            print("There is no discount to apply.")
        else:
            # Calculate discount amount and subtract from total
            # e.g. 20% off $1000 → $1000 * (20/100) = $200 off → $800
            self.total = self.total - (self.total * (self.discount / 100))
            print(f"After the discount, the total comes to ${self.total:.0f}.")

    # ── METHOD: void_last_transaction() ───────
    def void_last_transaction(self):
        """
        Removes the last transaction from the register.
        Subtracts its total from the running total.
        Removes its items from the items list.
        """
        if self.previous_transactions:
            # Get the last transaction
            last = self.previous_transactions.pop()

            # Subtract its value from total
            self.total -= last["price"] * last["quantity"]

            # Remove its items from the items list
            for _ in range(last["quantity"]):
                self.items.pop()
