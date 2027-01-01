class Student:
    def __init__(self,name,branch,skills):
       self.name=name
       self.branch=branch
       self.skills=skills
    def display_details(self):
        print("Student:",self.name)
        print("Branch:",self.branch)
        print("Skills:",self.skills)
    def add_skill(self,skill):
        self.skills.append(skill)
student1=Student("Sanjana","CSE",["Python","Git"])
student1.display_details()
student1.add_skill("Machine Learning")
print("\nAfter adding a skill")
student1.display_details()