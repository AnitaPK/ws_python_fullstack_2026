def addition(a,b):
    return a+b

def subtraction(a,b):
    return a-b

def multiplication(a,b):
    return a*b

def division(a,b):
    if b == 0:
        return 0
    
    return a/b

class Square:
    def __init__(self, num):
        self.num = num 
    def display_square(self):
        return self.num * self.num 
    

zero = 0