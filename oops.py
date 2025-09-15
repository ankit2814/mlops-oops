class employee:
    def __init__(self,name, email, id):
        self.name=name
        self.email=email
        self.id=id

    def travel(self, location):
        print(f"The employee is travellingto {location}")



new=employee("sam","123@gmail.com", 123)

print(new.id)