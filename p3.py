class technical:
    def coding(self):
        print("skills: coding in python")

class nontechnical:
    def managment(self):
        print("slills: project managment")

class employee(technical, nontechnical):
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print(f"employee name: {self.name}")

emp = employee("kavithri")
emp.show_name()
emp.coding()
emp.managment()