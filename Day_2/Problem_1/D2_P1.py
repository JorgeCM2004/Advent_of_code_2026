from pathlib import Path

input_path = Path(__file__).parent.parent / "input.txt"
output_path = Path(__file__).parent / "output.txt"

with open(input_path, "r") as file:
	line = file.readline().strip()

mapping = {
	"r": 0,
	"o": 1,
	"y": 2,
	"g": 3,
	"b": 4,
	"v": 5,
}
intructions = list(char for char in line)
last = "r"
out = 0
for current in intructions:
	res = mapping[current] - mapping[last]
	if res <= 0:
		res += 6
	out += res
	last = current

with open(output_path, "w") as file:
	file.write(str(out) + "\n")
