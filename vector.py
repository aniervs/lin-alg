from math import sqrt, cos, sin, pi, atan2

class Vector:
    def __init__(self, x: float, y: float):
        self.x = x 
        self.y = y 
    
    def length(self):
        return sqrt(self.x ** 2 + self.y ** 2)
    
    def angle(self):
        return atan2(self.y, self.x)
    
    @staticmethod
    def getFromPolar(angle: float, length: float) -> 'Vector':
        """
        angle: the angle is given in radians ()
        """
        return Vector(length * cos(angle), length * sin(angle))
    
    def __str__(self):
        return f"Vector(x = {round(self.x, 4)}, y = {round(self.y, 4)})"
    
    def __add__(self, other: 'Vector') -> 'Vector':
        return Vector(self.x + other.x, self.y + other.y)
    
    def __mul__(self, scalar: float) -> 'Vector':
        return Vector(self.x * scalar, self.y * scalar)
    
    def __neg__(self) -> 'Vector':
        return Vector(-self.x, -self.y)
    
    def __sub__(self, other: 'Vector') -> 'Vector':
        return Vector(self.x - other.x, self.y - other.y)
    
    def dot(self, other: 'Vector') -> float:
        return self.x * other.x + self.y * other.y
    
    
def main():
    v = Vector(sqrt(2) / 2, sqrt(2) / 2)
    assert abs(v.angle() - pi / 4) < 1e-6 
    assert abs(v.length() - 1) < 1e-6 
    
    print(v.angle() * 4) # this should print something close to pi = 3.141592...
    print(v.length()) # this should be around 1
    

if __name__ == '__main__':
    main()
    