class patient:
    def __init__(self,name,age,disease):
        self.name =name
        self.age =age
        self.disease =disease
    def display_details(self):
        print("patient Name:",self.name)
        print("patient Age:",self.age)
        print("patient Disease:",self.disease)

# Creating patient Object.
p1 =patient("Rahul",25,"Fever")

# Display patient Details .
p1.display_details()