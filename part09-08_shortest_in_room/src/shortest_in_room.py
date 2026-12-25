# WRITE YOUR SOLUTION HERE:
class Person:
    def __init__(self, name: str, height: int):
        self.name = name
        self.height = height

    def __str__(self):
        return self.name
class Room:
    def __init__(self):
        self.persons_list=[]
    def add(self, person: Person):
        self.persons_list.append(person)
    def is_empty(self):
        if len(self.persons_list) ==0:
            return True
        else:
            return False
    def print_contents(self):
        person_number=len(self.persons_list)
        total_height=0
        for person in self.persons_list:
            total_height+= person.height
        print(f"There are {person_number} persons in the room, and their combined height is {total_height} cm")
        for person in self.persons_list:
            print(f"{person.name} ({person.height} cm)")
    def shortest(self):
        min = 0
        shortest_person=""
        if len(self.persons_list)==0:
            return None
        else:
            for person in self.persons_list:
                if person.height <min or min ==0:
                    min=person.height
                    shortest_person = person
            return shortest_person
    def remove_shortest(self):
        if len(self.persons_list)==0:
            return None
        else:
            shortest_person =self.shortest()
            self.persons_list.remove(shortest_person)
            return shortest_person



if __name__ =="__main__":
    room = Room()

    room.add(Person("Lea", 183))
    room.add(Person("Kenya", 172))
    room.add(Person("Nina", 162))
    room.add(Person("Ally", 166))
    room.print_contents()

    print()

    removed = room.remove_shortest()
    print(f"Removed from room: {removed}")

    print()

    room.print_contents()

