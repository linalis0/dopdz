class Student:
    def __init__(self, name, days):
        self.name = name
        self.days = days
    def __iter__(self):
        def generator():
            for day in range(1, self.days + 1):
                yield f"День {day}: {self.name} учится "

        return generator()
yana = Student("Яна", 3)
for day in yana:
    print(day)