#multi level inheitance

class a:
    def __init__(self):
        self.a = 10
        self.b = 20


    def addition(self):
        self.c = self.a + self.b
        print("addition result:" , self.c)

class b(a):
    def subraction(self):
        self.c = self.a - self.b
        print("subraction result:" , self.c)


class c(b):
    def multipilcation(self):
        self.c = self.a * self.b
        print("multipilcation result:" , self.c)



result1 = c()
result1.addition()
result1.subraction()
result1.multipilcation()