from pathlib import Path
import re
import pandas as pd

# Πού βρίσκονται τα αρχεία
project_folder = Path(__file__).parent.parent
input_file = project_folder / "data" / "reviews_raw.csv"
output_file = project_folder / "data" / "reviews_clean.csv"


def clean_text(text):
    # Αν δεν είναι κείμενο (π.χ. κενό κελί), επέστρεψε άδειο
    if not isinstance(text, str):
        return ""
    text = text.lower()                               # 1. όλα πεζά
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)  # 2. σβήσε links
    text = re.sub(r"#(\w+)", r"\1", text)              # 3. #χιόνι -> χιόνι
    text = re.sub(r"[^\w\s]|[\d_]", " ", text)         # 4. σβήσε στίξη, emoji, αριθμούς
    text = re.sub(r"\s+", " ", text).strip()           # 5. ένα κενό ανάμεσα στις λέξεις
    return text


# Διάβασε τις ακατέργαστες κριτικές
reviews = pd.read_csv(input_file)
print("Κριτικές πριν:", len(reviews))

# Σβήσε διπλότυπα: ίδια τοποθεσία + ίδιο κείμενο
reviews = reviews.drop_duplicates(subset=["location_id", "text"])
print("Μετά τα διπλότυπα:", len(reviews))

# Καθάρισε κάθε κείμενο, σε νέα στήλη
reviews["text_clean"] = reviews["text"].apply(clean_text)

# Μέτρα τις λέξεις και κράτα μόνο όσες έχουν τουλάχιστον μία
reviews["n_words"] = reviews["text_clean"].str.split().str.len()
reviews = reviews[reviews["n_words"] > 0]
print("Μετά τις άδειες:", len(reviews))

# Δείξε πριν και μετά
print(reviews[["text", "text_clean"]])

# Αποθήκευση
reviews.to_csv(output_file, index=False, encoding="utf-8-sig")
print("Αποθηκεύτηκαν στο", output_file)