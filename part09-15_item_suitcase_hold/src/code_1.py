# Write your solution here:
class Item:
    def __init__(self, name:str, weight:int):
        self.__name = name
        self.__weight = weight
    def __str__(self):
        return f"{self.__name} ({self.__weight} kg)"
    def name(self):
        return self.__name
    def weight(self):
        return self.__weight
class Suitcase:
    def __init__(self, max_weight:int):
        self.max_weight=max_weight
        self.items=[]
        self.counts=0
        self.total_weight=0
    def add_item(self, item:Item):
        if self.total_weight + item.weight() <= self.max_weight:
            self.items.append(item)
            self.total_weight+= item.weight()
            self.counts+=1
    def __str__(self):
        if self.counts==1:
            return f"{self.counts} item ({self.total_weight} kg)"
        else:
            return f"{self.counts} items ({self.total_weight} kg)"
    def print_items(self):
        for item in self.items:
            print(item)
    def weight(self):
        return self.total_weight
    def heaviest_item(self):
        heaviest_item=None
        heaviest=0
        for item in self.items:
            if heaviest==0 or item.weight()> heaviest:
                heaviest=item.weight()
                heaviest_item=item
        return heaviest_item
class CargoHold:
    def __init__(self,maxi_weight:int):
     self.maxi_weight=maxi_weight
     self.hold_weight=0
     self.suitcases=[]
     self.space=maxi_weight

    def add_suitcase(self, suitcase: Suitcase):
        if self.hold_weight + suitcase.weight() <= self.maxi_weight:
            self.suitcases.append(suitcase)
            self.hold_weight+=suitcase.weight()
            self.space=self.maxi_weight-self.hold_weight
    

    def __str__(self):
        if len(self.suitcases)==1:
            return f"{len(self.suitcases)} suitcase, space for {self.space} kg"
        else:
            return f"{len(self.suitcases)} suitcases, space for {self.space} kg"
    def print_items(self):
        if len(self.suitcases)>0:
            for suitcase in self.suitcases:
                suitcase.print_items()



if __name__ == "__main__":
    book = Item("ABC Book", 2)
    phone = Item("Nokia 3210", 1)
    brick = Item("Brick", 4)

    adas_suitcase = Suitcase(10)
    adas_suitcase.add_item(book)
    adas_suitcase.add_item(phone)
    adas_suitcase.print_items()

    peters_suitcase = Suitcase(10)
    peters_suitcase.add_item(brick)
    peters_suitcase.print_items()

    cargo_hold = CargoHold(1000)
    cargo_hold.add_suitcase(adas_suitcase)
    cargo_hold.add_suitcase(peters_suitcase)

    print("The suitcases in the cargo hold contain the following items:")
    cargo_hold.print_items()
    # The suitcases in the cargo hold contain the following items:
    # ABC Book (2 kg)
    # Nokia 3210 (1 kg)
    # Brick (4 kg)