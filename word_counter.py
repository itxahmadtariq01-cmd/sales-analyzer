import os
from collections import Counter
file_path = "sample_text.txt"
stopwords = {"the", "is", "and", "in", "to", "of", "a", "it", "on", "that", "this", "for", "with", "as"}
if not os.path.isfile(file_path):
    print(f"File '{file_path}' not exist")
else:
    with open(file_path,"r") as file:
        text_content = file.read().strip()
        # Testing git commit workflow
    if not text_content:
        print("File is empty")
    else:
        print("File is read successfully")
        raw_words = text_content.lower().split()
        cleaned_words = []
        for word in raw_words:
            if word not in stopwords:
                cleaned_words.append(word)
        word_counts = Counter(cleaned_words)
        top_10_words = word_counts.most_common(10)
        print("\n--- Top 10 Most Common Words ---")
        for word, count in top_10_words:
            print(f"'{word}': {count} ")