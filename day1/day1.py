import heapq

TOP_K_ELEMENTS = 3

def multiplier(ids, findLargest = False):
    freqs = {}
    for id in ids:
        if freqs.get(id) == None:
            freqs[id] = 0
        freqs[id] += 1
    
    heap = []
    for id, freq in freqs.items():
        frequency = freq * 1 if findLargest else -1
        heapq.heappush(heap, (frequency * freq, id))
        if len(heap) > TOP_K_ELEMENTS:
            heapq.heappop(heap)
    
    total = 1
    for i in range(TOP_K_ELEMENTS):
        total *= int(heapq.heappop(heap)[1])
    return total
    
with open("input.txt", "r") as input_file:
    lines = input_file.read().splitlines()
    
    result = multiplier(lines, True)
    print(f"Part One: {result}")
    
    result = multiplier(lines, False)
    print(f"Part Two: {result}")