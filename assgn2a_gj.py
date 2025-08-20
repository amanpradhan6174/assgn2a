from mylib import GaussJordanSolver

# Read matrix from file
input_file = 'assgn_2a_matva.txt'
output_file = 'output2a.txt'

matrix = []
with open(input_file, 'r') as f:
    for line in f:
        if line.strip():
            matrix.append([float(x) for x in line.strip().split()])

solver = GaussJordanSolver(matrix)
solution = solver.solve()

# Output all steps to output file
with open(output_file, 'w') as fout:
    fout.write(solver.get_log())

# Print to console as well
print(solver.get_log())
