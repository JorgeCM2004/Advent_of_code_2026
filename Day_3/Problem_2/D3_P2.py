from pathlib import Path

input_path = Path(__file__).parent.parent / "input.txt"
output_path = Path(__file__).parent / "output.txt"


with open(input_path, "r") as file:
	lines = file.readlines()

bounds = len(lines) - 1

out = 0
for row, line in enumerate(lines):
	for col in range(len(line)):
		if line[col] != "#":
			continue
		for new_row in range(row, len(lines)):
			new_line = lines[new_row]
			for new_col in range(col + 1, len(line)):
				if new_line[new_col] != "#":
					continue
				row_dif = new_row - row
				col_dif = new_col - col
				p1 = (row + col_dif, col - row_dif)
				p2 = (new_row + col_dif, new_col - row_dif)
				if (
					p1[0] <= bounds
					and p1[0] >= 0
					and p1[1] <= bounds
					and p1[1] >= 0
					and p2[0] <= bounds
					and p2[0] >= 0
					and p2[1] <= bounds
					and p2[1] >= 0
					and lines[p1[0]][p1[1]] == "#"
					and lines[p2[0]][p2[1]] == "#"
				):
					out += 1

with open(output_path, "w") as file:
	file.write(str(out) + "\n")
