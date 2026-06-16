#constructor
class Family():
    def __init__(self,name,age,job,relation):
        self.name=name
        self.age=age
        self.job=job
        self.relation=relation

    def eating(self):
            print("the family is eating together")

object1=Family("Zayaan",15,"student","son")
object2=Family("Nasee",40,"engineer","mother")
print(object1.age)
print(object2.relation)
object1.eating()