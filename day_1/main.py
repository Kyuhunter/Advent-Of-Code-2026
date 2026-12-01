numbers = dict()

top_N = False
N = 3

with open('./input1.txt') as f:
    for line in f:
        id = int(line.strip())
        if numbers.get(id) is None:
            numbers[id] = 0

        numbers[id] = numbers[id] + 1

most_frequent = dict(
    sorted(numbers.items(), key=lambda x: x[1], reverse=top_N)[:N])


res = most_frequent.popitem()[0]

for item in most_frequent.keys():
    res = res * item

print(res)
