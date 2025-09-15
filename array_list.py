class Array:
    def __init__(self):
        self.fruits = [] 


    def add_fruit(self, fruit:str):
        self.fruits.append(fruit)
        print(f"{fruit} added")

    def remove_fruit(self, fruit:str):
        if fruit in self.fruits:
            self.fruits.remove(fruit)
            print(f"{fruit} removed")
        else:
            print(f"{fruit} not found")

    def pop_fruit(self, index:int):
        if self.fruits:
            removed = self.fruits.pop(index)
            print(f"{removed} was popped")
        else:
            print("No fruits to pop.")

    def insert_fruit(self, index:int, fruit:str):
        self.fruits.insert(index, fruit)
        print(f"{fruit} inserted")

    def total_fruits(self):
        if self.fruits:
            print(f"{self.fruits}")
        else:
            print("No fruits available in the list.")
