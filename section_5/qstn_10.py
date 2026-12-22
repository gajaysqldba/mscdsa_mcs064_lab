def get_subsets(elements):
    if len(elements) == 0:
        return [[]]
    
    first = elements[0]
    rest_subsets = get_subsets(elements[1:])
    
    with_first = [[first] + subset for subset in rest_subsets]
    return rest_subsets + with_first

data = [1, 2, 3]
print("All subsets:", get_subsets(data))