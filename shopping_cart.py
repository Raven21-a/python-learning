class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def clear(self):
        self.items.clear()

    def get_item_count(self):
        return len(self.items)