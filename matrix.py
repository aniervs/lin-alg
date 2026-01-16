# Implement a Matrix class with the following attributes:
# - entries: this will be a list containing the entries of the matrix

# implement the following methods:
# __str__: to print the matrix 
# __getitem__(row_idx, col_idx): returns the entry at the given row index and column index 
# __add__(other: Matrix) -> Matrix: adds the matrices (THIS SHOULD CHECK THEY're compatible for addition, and raise an error if they're not)
# __mul__(other: Matrix) -> Matrix: multiplies the matrices (THIS SHOULD CHECK THEY're compatible for multiplication, and if they're not it should raise an ERROR)
# __mul__(scalar: float) -> Matrix: multiplies with a scalar 

# anything else you'd like to add 

# TEST IT WITH THE MATRICES FROM THE EXERCISES IN THE CLASS!

from copy import deepcopy

class Matrix:
    def __init__(self, entries: list[list[float]]):
        self.entries = entries 
        for row_idx in range(len(entries) - 1):
            assert len(entries[row_idx]) == len(entries[row_idx + 1])
        # entries[0] -> row 0
        # entries[1] -> row 1
        # ...
        
    def __str__(self):
        return "Matrix(\n" + "\n".join([str(row) for row in self.entries]) + "\n)"
    
    def __getitem__(self, index: tuple[int, int]):
        row_idx, col_idx = index
        return self.entries[row_idx][col_idx]
    
    def __setitem__(self, index: tuple[int,int], value: float):
        row_idx, col_idx = index
        self.entries[row_idx][col_idx] = value
    
    def shape(self):
        return len(self.entries), len(self.entries[0])
    
    @staticmethod
    def zeros(n_rows: int, n_cols: int):
        """returns a matrix full zeroes with shape (n_rows, n_cols)"""
        entries = [[0 for _ in range(n_cols)] for _ in range(n_rows)]
        return Matrix(entries)    
    
    def transpose(self) -> 'Matrix':
        # 5x3 -> 3x5
        n_rows, n_cols = self.shape()
        new_matrix = Matrix.zeros(n_cols, n_rows)
        for i in range(n_rows):
            for j in range(n_cols):
                new_matrix[j, i] = self[i, j]
        return new_matrix
    
    @staticmethod
    def identity(n_rows: int) -> 'Matrix':
        new_matrix = Matrix.zeros(n_rows, n_rows)
        for i in range(n_rows):
            new_matrix[i, i] = 1
            
        return new_matrix
    
    def inverse(self) -> 'Matrix':
        n_rows, n_cols = self.shape()
        assert n_rows == n_cols, "The matrix should be a square matrix"
        
        new_matrix = Matrix.zeros(n_rows, n_cols)
        new_matrix.entries = deepcopy(self.entries)
        
        result_matrix = Matrix.identity(n_rows)
        
        for i in range(n_rows):
            # make the matrix at (i, i) == 1
            a_ii = new_matrix[i, i]
            # dividing the row i by A[i, i], so that we have A[i, i] = 1 
            for j in range(n_cols):
                new_matrix[i, j] /= a_ii 
                result_matrix[i, j] /= a_ii
                
            # eliminating the variable i on all the equations below i
            for j in range(i + 1, n_rows):
                # I want to make A[j][i] = 0
                # so I have to do something like
                # row_j = row_j - A[j][i] * row_i
                a_ji = new_matrix[j, i]
                for k in range(n_cols):
                    new_matrix[j, k] -= a_ji * new_matrix[i, k]
                    result_matrix[j, k] -= a_ji * result_matrix[i, k]
        
        # print("INTERMEDIATE STEP\n================\n")
        # print("UPPER TRIANGULAR MATRIX")
        # print(new_matrix)
        # print()
        # print("LOWER TRIANGULAR MATRIX")
        # print(result_matrix)
        
        for i in range(n_rows - 1, -1, -1):
            # going down from the last row till the first row
            for j in range(i - 1, -1, -1):
                # eliminate the variable i on the row j
                a_ji = new_matrix[j, i]
                for k in range(n_cols):
                    new_matrix[j, k] -= a_ji * new_matrix[i, k]
                    result_matrix[j, k] -= a_ji * result_matrix[i, k]

        return result_matrix
        
    
    def __add__(self, other: 'Matrix') -> 'Matrix':
        # check that they're compatible for addition
        
        assert self.shape() == other.shape(),  "Shapes don't match"
        
        n_rows, n_cols = self.shape()
        new_matrix = Matrix.zeros(n_rows, n_cols)
        
        # C = A + B
        # C[i][j] = A[i][j] + B[i][j]
        
        for i in range(n_rows):
            for j in range(n_cols):
                new_matrix[i, j] = self[i, j] + other[i, j]

        return new_matrix
    
    def mul_scalar(self, scalar: float) -> 'Matrix':
        n_rows, n_cols = self.shape()
        new_matrix = Matrix.zeros(n_rows, n_cols)
        for i in range(n_rows):
            for j in range(n_cols):
                new_matrix[i, j] = self[i, j] * scalar 
        return new_matrix

    def mul_matrix(self, other: 'Matrix') -> 'Matrix':
        # check compatibility
        N, K = self.shape()
        M, T = other.shape()
        
        assert K == M, "Shapes don't match"
        new_matrix = Matrix.zeros(N, T)
        for i in range(N):
            for j in range(T):
                for h in range(K):
                    new_matrix[i, j] += self[i, h] * other[h, j]

        return new_matrix
    
    
    def __mul__(self, other) -> 'Matrix':
        if isinstance(other, (float, int)):
            print('multiplying by scalar')
            return self.mul_scalar(other)
        else:
            return self.mul_matrix(other)
            
    def __eq__(self, other: 'Matrix') -> bool:
        if self.shape() != other.shape():
            return False 
        n_rows, n_cols = self.shape()
        for i in range(n_rows):
            for j in range(n_cols):
                if self[i, j] != other[i, j]:
                    return False 
        return True 
        
def main():
    a = Matrix([
        [1, 2, 1],
        [2, 7, 2],
        [3, 6, 1],
    ])
    
    a_inv = a.inverse()
    
    
    b = a * a_inv 
    iden = Matrix.identity(3)
    for i in range(3):
        for j in range(3):
            assert abs(b[i, j] - iden[i, j]) < 1e-9
            
    print("All done!!!")
    

if __name__ == '__main__':
    main()
        