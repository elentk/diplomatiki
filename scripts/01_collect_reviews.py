from pathlib import Path
import pandas as pd  

# που βρισκονται τα αρχεια
project_folder = Path(__file__).parent.parent
locations_file = project_folder / "data" / "locations.csv"
output_file = project_folder / "data" / "reviews_raw.csv"


def get_reviews(location):
    # ΠΡΟΣΩΡΙΝΟ: δοκιμαστικες κριτικες.
    # Αργοτερα θα μπει η κληση στο API.
    return [
        {"date": "2026-01-15", "rating": 5, "language": "el", "text": "Δοκιμαστική κριτική"},
        {"date": "2026-02-03", "rating": 2, "language": "en", "text": "Test review"},
    ]


# διαβαζει τον πινακα των τοποθεσιων 
locations = pd.read_csv(locations_file)

# Εδω θα μαζεψουμε τις κριτικες απο ολες τις τοποθεσιες
all_reviews = []

# ελεγχος αρχειου: αν υπαρχει το ιδιο αρχειο απλα το προσπερνα αλλιως προσθετει μονο τις νεες κριτικες
if output_file.exists():
    old_reviews = pd.read_csv(output_file)
else:
    old_reviews = pd.DataFrame(columns=["location_id", "text"])

#  κριτικς (τοποθεσία + κείμενο) υπαρχουν ηδη στο αρχειο
existing = set(zip(old_reviews["location_id"], old_reviews["text"]))

for index, row in locations.iterrows():
    reviews = get_reviews(row)
    for review in reviews:
        review["location_id"] = row["location_id"]
        review["source"] = "test"
        # Πρόσθεσε την κριτική μόνο αν δεν υπάρχει ήδη στο αρχείο
        if (review["location_id"], review["text"]) not in existing:
            all_reviews.append(review)
    print(row["name_en"], "->", len(reviews), "κριτικές")

# κανει τις νεες κριτικες πινακα
new_reviews = pd.DataFrame(all_reviews)

# ενωνει παλιες + νεες σε εναν πινακα
reviews_table = pd.concat([old_reviews, new_reviews], ignore_index=True)

# αποθηκευει ολες τις κριτικες στο reviews_raw.csv
reviews_table.to_csv(output_file, index=False, encoding="utf-8-sig")

# δειχνει ποσες υπηρχαν, ποσες νεες και ποσες συνολικα
print("Υπήρχαν:", len(old_reviews), "| Νέες:", len(new_reviews), "| Σύνολο:", len(reviews_table))
print("Αποθηκεύτηκαν στο", output_file)