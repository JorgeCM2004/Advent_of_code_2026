from pathlib import Path

input_path = Path(__file__).parent.parent / "input.txt"
output_path = Path(__file__).parent / "output.txt"

with open(input_path, "r") as file:
	lines = file.readlines()

counter = {}
for line in lines:
	line = int(line.strip())
	if line in counter.keys():
		counter[line] += 1
	else:
		counter[line] = 1

counter = sorted(counter.items(), key=lambda d: d[1], reverse=False)
out = 1

for i in range(3):
	out *= counter[i][0]

with open(output_path, "w") as file:
    file.write(str(out) + "\n")
