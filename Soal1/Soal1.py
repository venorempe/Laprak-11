data_dict = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

print(f"{'key':<8} {'value':<8} {'item':<8}")

for i, (key, value) in enumerate(data_dict.items(), start=1):
    print(f"{key:<8} {value:<8} {i:<8}")