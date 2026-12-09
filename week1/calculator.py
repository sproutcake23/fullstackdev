class Calculator():
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def add(self):
        return self.a+self.b
    def sub(self):
        return self.a-self.b
    def mult(self):
        return self.a*self.b
    def div(self):
        return self.a/self.b


a = float(input("Enter a :"))
b = float(input("Enter b :"))
calc = Calculator(a,b)

while True:
    print("Choose the operation.....\n"
          "1.Addition\n2.Subraction\n3.Multiplication\n"
          "4.Division\nEnter 0 to exit\n")
    inp = int(input("Choose the option :"))
    if inp == 0:
        print("Exiting...")
        break
    elif inp == 1:
        print(calc.add())
    elif inp == 2:
        print(calc.sub())
    elif inp == 3:
        print(calc.mult())
    elif inp == 4:
        try:
            print(calc.div())
        except ZeroDivisionError as e:
            print("You cannot divide a number by zero")