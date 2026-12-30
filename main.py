"""A one-sentence excuse, confessed by the bus itself."""

EXCUSE = "I saw you sprinting with one shoelace loose and your coffee held like a torch, but my brakes were sulking from the corner pothole, so I rolled past pretending you were waving at the pigeons."

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(EXCUSE + "\n")
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1 and len(EXCUSE) <= 190
    print(EXCUSE)
