from pathlib import Path

input_path = Path(__file__).parent.parent / "input.txt"
output_path = Path(__file__).parent / "output.txt"

with open(input_path, "r") as file:
	line = file.readline().strip()

count = {
	"r": line.count("r"),
	"v": line.count("v"),
	"b": line.count("b"),
	"g": line.count("g"),
	"y": line.count("y"),
	"o": line.count("o"),
}

mapping = {
	"r": 0,
	"v": 1,
	"b": 2,
	"g": 3,
	"y": 4,
	"o": 5,
}

out = 0
last = "r"

for k, v in count.items():
	if v == 0:
		continue
	if last != k:
		v -= 1
		out += 6 - (mapping[k] - mapping[last])
	out += v * 6
	last = k

with open(output_path, "w") as file:
	file.write(str(out) + "\n")
