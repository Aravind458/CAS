def find_pairs(lst, target): 
    pairs = [] 
    seen = set() 
    for num in lst: 
        complement = target - num 
        if complement in lst:
            current_pair = (min(num, complement), max(num, complement))
            if current_pair not in seen: 
                pairs.append(current_pair) 
                seen.add(current_pair) 
    return pairs 
# Example input 
numbers = [2, 4, 3, 5, 7, 8, -1] 
target = 6 
result = find_pairs(numbers, target) 
print(result)  # Output: [(2, 4), (3, 3), (7, -1)]