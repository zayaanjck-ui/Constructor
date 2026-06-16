class Mobile():
    def __init__(self,brand,color,size,price):
        self.brand=brand
        self.color=color
        self.size=size
        self.price=price
    def calling(self):
        print("the mobile is ringing")

object1=Mobile("Apple","black","10 cm",80000)
object2=Mobile("Android","red","12 cm",50000)
print(object1.color)
print(object2.color)
object1.calling()