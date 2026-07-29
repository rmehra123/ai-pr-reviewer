def process_data(data):
    # Messy code with no type hints or docstring
    res = []
    for i in range(len(data)):
        if data[i] != None:
            res.append(data[i] * 2)
    return res