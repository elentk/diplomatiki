from pathlib import Path
import re
import pandas as pd

# τοποθεσια των αρχειων
project_folder = Path(__file__).parent.parent
input_file = project_folder / "data" / "reviews_raw.csv"
output_file = project_folder / "data" / "reviews_clean.csv"


def clean_text(text):
    #φιλτραρισμα επιστρεφει κενο αν δδεν βρει κειμενο
    if not isinstance(text, str):
        return ""
    text = text.lower()                                   # 1 - πεζα
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)    # 2 - σβηνει οτι λινκ βρει
    text = re.sub(r"#(\w+)", r"\1", text)                 # 3 - σβηνει οτι συμβολο hashtags (#) βρει
    text = re.sub(r"[^\w\s]|[\d_]", " ", text)            # 4 - σβηνει σημεια στιξεις, αριθμους κααι εμοτζι
    text = re.sub(r"\s+", " ", text).strip()              # 5 - σε περιπτοση που υπαρχει παραπανω απο ενα κενο αναμεσα στις λεξεις αφηνει μονο ενα
    return text


# διαβαζει ακατεργαστες κριτικες
reviews = pd.read_csv(input_file)
print("Κριτικές πριν:", len(reviews))

# σβηνει διπλοτυπες κριτικες(ιδιες τοποθεσιες και ιδιο κειμενο)
reviews = reviews.drop_duplicates(subset=["location_id", "text"])
print("Μετά τα διπλότυπα:", len(reviews))

# φιλτραρει ταα κειμενα σε νεα στηλη
reviews["text_clean"] = reviews["text"].apply(clean_text)

# μετρα τις λεξεις και κρατα μια απο την καθε μια
reviews["n_words"] = reviews["text_clean"].str.split().str.len()
reviews = reviews[reviews["n_words"] > 0]
print("Μετά τις άδειες:", len(reviews))

# δειχνει πριν και μετα 
print(reviews[["text", "text_clean"]])

# Κράτα μόνο τις στήλες που χρειάζονται, με το καθαρό κείμενο (όχι το αρχικό)
reviews = reviews[["location_id", "source", "date", "rating", "language", "text_clean", "n_words"]]

# Αποθηκευση
reviews.to_csv(output_file, index=False, encoding="utf-8-sig")
print("Αποθηκεύτηκαν στο", output_file)