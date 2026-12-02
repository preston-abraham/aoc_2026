# %%
# Part 1
with open("input.txt", "r") as f:
    raw_inp = f.read()
sample_inp = "groovyyoyo"
waypoints = [i for i in "roygbv"]

distance_map = {
    j: {i: (waypoints.index(i) - waypoints.index(j) - 1) % 6 + 1 for i in waypoints}
    for j in waypoints
}
distance = 0

inp = "r" + raw_inp

for i in range(1, len(inp)):
    move = distance_map[inp[i - 1]][inp[i]]
    distance += move
distance
# %%
# Part 2
distance = 0
new_inp = ""
for w in ["r", "v", "b", "g", "y", "o"]:
    new_inp += w * raw_inp.count(w)
new_inp = "r" + new_inp
print(new_inp)
for i in range(1, len(new_inp)):
    move = distance_map[new_inp[i - 1]][new_inp[i]]
    distance += move
distance
