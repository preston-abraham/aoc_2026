
# Part 1
with open('input.txt','r') as f:
    inp = f.read()

nums = list(map(int, inp.split('\n')))
counts = {}
for num in nums:
    if num in counts.keys():
        counts[num] += 1
    else:
        counts[num] = 1
counts
sorted_counts = sorted(counts.items(),key = lambda x:x[1],reverse=True)
top_three = [i[0] for i in sorted_counts[:3]]
answer = top_three[0] * top_three[1] * top_three[2]
answer


# Part 2
sorted_counts = sorted(counts.items(),key = lambda x:x[1])
top_three = [i[0] for i in sorted_counts[:3]]
answer = top_three[0] * top_three[1] * top_three[2]
answer
