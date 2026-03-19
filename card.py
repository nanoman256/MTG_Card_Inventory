class Card:
    def __init__(self):
        self.card_name = None
        self.card_type = None
        self.card_color = None
        self.card_ability = None
        self.card_toughness = None
        self.card_power = None
        self.card_mana_cost = None
        self.count = 1;
    def set_card_name(self, card_name):
        self.card_name = card_name
        return self
    def set_card_type(self, card_type):
        self.card_type = card_type
    def set_card_color(self, card_color):
        self.card_color = card_color
    def set_card_ability(self, card_ability):
        self.card_ability = card_ability
    def set_card_toughness(self, card_toughness):
        self.card_toughness = card_toughness
    def set_card_power(self, card_power):
        self.card_power = card_power
    def set_card_mana_cost(self, card_mana_cost):
        self.card_mana_cost = card_mana_cost
    def set_count(self, count):
        self.count = count

