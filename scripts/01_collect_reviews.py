from pathlib import Path
import pandas as pd  

# Πού βρίσκονται τα αρχεία
project_folder = Path(__file__).parent.parent
locations_file = project_folder / "data" / "locations.csv"
output_file = project_folder / "data" / "reviews_raw.csv"


def get_reviews(location):
    # ΠΡΟΣΩΡΙΝΟ: δοκιμαστικές κριτικές.
    # Αργότερα εδώ θα μπει η κλήση στο API.
    return [
        {"date": "2026-01-15", "rating": 5, "language": "el", "text": "Δοκιμαστική κριτική"},
        {"date": "2026-02-03", "rating": 2, "language": "en", "text": "Test review"},
    ]


# Διάβασε τον πίνακα τοποθεσιών
locations = pd.read_csv(locations_file)

# Εδώ θα μαζέψουμε όλες τις κριτικές από όλες τις τοποθεσίες
all_reviews = []

for index, row in locations.iterrows():
    reviews = get_reviews(row)
    for review in reviews:
        review["location_id"] = row["location_id"]
        review["source"] = "test"
        all_reviews.append(review)
    print(row["name_en"], "->", len(reviews), "κριτικές")

# Από λίστα σε πίνακα, και αποθήκευση σε CSV
reviews_table = pd.DataFrame(all_reviews)
reviews_table.to_csv(output_file, index=False, encoding="utf-8-sig")

print("Αποθηκεύτηκαν", len(reviews_table), "κριτικές στο", output_file)