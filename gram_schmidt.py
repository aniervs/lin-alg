from math import gcd 

class Fraction:
    def __init__(self, top: int, bottom: int = 1):
        assert bottom != 0, 'Division by ZEROO!!! WHATTT???'
        
        g = gcd(top, bottom)
        
        self.top = top // g
        self.bottom = bottom // g
        
    def __add__(self, other: 'Fraction') -> 'Fraction':
        # a / b + c / d = (a * d + c * b) / (b * d)
        return Fraction(top = self.top * other.bottom + other.top * self.bottom, bottom = self.bottom * other.bottom)
    
    def __sub__(self, other: 'Fraction') -> 'Fraction':
        # a / b - c / d = (a * d - c * b) / (b * d)
        return Fraction(top = self.top * other.bottom - other.top * self.bottom, bottom = self.bottom * other.bottom)
    
    def __mul__(self, other: 'Fraction') -> 'Fraction':
        # a / b  * c / d = (a * c) / (b * d)
        return Fraction(self.top * other.top, self.bottom * other.bottom)

    def __truediv__(self, other: 'Fraction') -> 'Fraction':
        return self * Fraction(other.bottom, other.top)

    def __str__(self):
        return f"{self.top} / {self.bottom}"
    
    def __repr__(self):
        return str(self)
    
    def __ne__(self, other: 'Fraction') -> bool:
        # a / b == c / d iff a * d == b * c 
        return self.top * other.bottom != self.bottom * other.top 
    
    def __float__(self) -> float:
        return self.top / self.bottom

class Vector:
    def __init__(self, lst: list[Fraction]):
        self.lst = lst 
        
    def __add__(self, other : 'Vector') -> 'Vector':
        assert len(self.lst) == len(other.lst)
        
        new_list = [
            self.lst[i] + other.lst[i]
            for i in range(len(self.lst))
        ]
        
        return Vector(new_list)
    
    def __sub__(self, other : 'Vector') -> 'Vector':
        assert len(self.lst) == len(other.lst)
        
        new_list = [
            self.lst[i] - other.lst[i]
            for i in range(len(self.lst))
        ]
        
        return Vector(new_list)
    
    def dot_product(self, other: 'Vector') -> Fraction:
        assert len(self.lst) == len(other.lst)
        
        result = Fraction(0)
        for i in range(len(self.lst)):
            result = result + self.lst[i] * other.lst[i]
        return result 
        
    def mul_by_scalar(self, scalar: Fraction) -> 'Vector':
        new_list = [entry * scalar for entry in self.lst]
        return Vector(new_list)
    
    def __mul__(self, other):
        if isinstance(other, Fraction):
            return self.mul_by_scalar(other)
        return self.dot_product(other)
    
    def norm_squared(self) -> Fraction:
        return self.dot_product(self)
    
    # def normalize(self) -> 'Vector':
    #     norm = self.norm_squared() ** (1 / 2)
    #     return Vector([entry / norm for entry in self.lst])
    
    def __str__(self):
        return f"Vector({str(self.lst)})"
    
    def __repr__(self):
        return str(self)
    
def gram_schmidt_orthogonalization(basis: list[Vector]) -> list[Vector]:
    new_list = []

    new_list.append(basis[0])
    
    for i in range(1, len(basis)):
        new_vector = basis[i]
        for j in range(0, i):
            new_vector -= new_list[j] * (basis[i] * new_list[j] / new_list[j].norm_squared())
            
        new_list.append(new_vector)
        
    # new_list = [vector.normalize() for vector in new_list]
    
    return new_list 
 
def test_orthogonality(basis: list[Vector]) -> bool:
    for i in range(len(basis)):
        for j in range(i + 1, len(basis)):
            # check that basis[i] and basis[j] are orthogonal
            if basis[i] * basis[j] != Fraction(0):
                return False 
    return True 

def main():
    basis = [
        Vector([Fraction(8), Fraction(1), Fraction(3)]),
        Vector([Fraction(3), Fraction(0), Fraction(1)]),
        Vector([Fraction(1), Fraction(2), Fraction(3)]),
    ]    
    
    for vector in basis:
        print(vector, '-->', vector.norm_squared())

    orthogonal_basis = gram_schmidt_orthogonalization(basis)

    
    print("AFTER ORTHOGONALIZATION")
    for vector in orthogonal_basis:
        print(vector, '-->', vector.norm_squared(), '-->', float(vector.norm_squared()))
        
    print(test_orthogonality(orthogonal_basis))
    
    
if __name__ == '__main__':
    main()
    
        
        



