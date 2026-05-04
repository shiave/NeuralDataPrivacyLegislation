import json

with open("neural_privacy_bills.json", "r") as f:
    bills = json.load(f)

for bill in bills:
    print("\n---", bill["jurisdiction"], "---")

    with open(bill["text_file"], "r") as f:
        text = f.read()

    bill["raw_text"] = text  # <-- important step

    print(text[:500])