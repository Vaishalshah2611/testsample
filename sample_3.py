def process_items():
    items = range(100)
    for item in items:
        if item % 2 == 0:
            for i in range(5):
                if i == 2:
                    print(f"Processing: {item} - {i}")
                else:
                    print("Skipping")

process_items()
