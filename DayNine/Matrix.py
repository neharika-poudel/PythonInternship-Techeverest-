# Transpose of a 3x3 matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

rows = len(matrix)
cols = len(matrix[0])
trans = []

for i in range(cols):
    new_row = []
    for j in range(rows):
        new_row.append(matrix[j][i])
    trans.append(new_row)

print("Original Matrix:")
for r in matrix:
    print(r)

print("\ntransposed Matrix:")
for r in trans:
    print(r)
