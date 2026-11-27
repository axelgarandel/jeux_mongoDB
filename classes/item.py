class Item:
    def __init__(self, name, description, dropRate, rarity, item_type, stats):
        if type(self) is Item:
            raise TypeError("Item est une classe abstraite")
        self.name = name
        self.description = description
        self.dropRate = dropRate
        self.rarity = rarity
        self.item_type = item_type
        self.stats = stats

    def __str__(self):
        return self.name
