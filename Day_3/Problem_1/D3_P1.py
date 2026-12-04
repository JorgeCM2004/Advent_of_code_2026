from pathlib import Path

input_path = Path(__file__).parent.parent / "input.txt"
output_path = Path(__file__).parent / "output.txt"


with open(input_path, "r") as file:
	lines = file.readlines()

bounds = len(lines) - 1

out = 0
row = 0
for line in lines:
	for i in range(len(line)):
		if line[i] != "#":
			continue
		for j in range(i + 1, len(line)):
			if line[j] != "#":
				continue
			size = j - i
			if (
				row + size <= bounds
				and lines[row + size][i] == "#"
				and lines[row + size][j] == "#"
			):
				out += 1
	row += 1

with open(output_path, "w") as file:
	file.write(str(out) + "\n")
