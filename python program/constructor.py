#using constructor
class student:
    no_of_leaves=8
    def __init__(self,aname,fees,arole):
        self.name=aname
        self.fees=fees
        self.role=arole

    def printdetails(self):
        return f"name is {self.name} and fees is {self.fees}"

vivek=student("vivek",12500,"stu")
#tushar=student()
print(vivek.printdetails())
class student:
    no_of_leaves=8
    
#using self var only
    def printdetails(self):
        return f"name is {self.name} and standard is {self.std}"

vivek=student()
tushar=student()



vivek.name="vivek"
vivek.std=12
vivek.sect=1
tushar.name="tushar"
tushar.std=14
tushar.sect=1
print(vivek.printdetails())