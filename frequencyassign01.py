import string
from collections import Counter
import csv
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Function to read the text file
def read_file(file_name):
    with open(file_name, 'r', encoding='utf-8') as file:
        text = file.read()
    return text
# Function to remove punctuation and convert text to lowercase
def clean_text(text):
    translator = str.maketrans('', '', string.punctuation)
    return text.translate(translator).lower()
# Function to count word frequencies
def count_word_frequencies(text, stopwords):
    words = text.split()
    filtered_words = [word for word in words if word not in stopwords]
    return Counter(filtered_words)
# Function to save word counts to a file
def save_to_file(word_counts, output_file):
    with open(output_file, 'w', encoding='utf-8') as file:
        for word, count in word_counts.items():
            file.write(f"{word}: {count}\n")
# Function to save results to a CSV file
def save_to_csv(word_counts, output_csv):
    with open(output_csv, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Word", "Frequency"])
        for word, count in word_counts.items():
            writer.writerow([word, count])
# Function to generate a word cloud
def generate_word_cloud(word_counts):
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(word_counts)
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis("off")
    plt.show()

if __name__ == "__main__":
    input_file = input_file = r"C:\Users\Mayank Tanishk\OneDrive\Desktop\Python lab\input.txt"
    text = read_file(input_file)
    cleaned_text = clean_text(text)
    stopwords = {"the", "is", "and", "to", "a"}
    word_counts = count_word_frequencies(cleaned_text, stopwords)
    sorted_word_counts = dict(sorted(word_counts.items(), key=lambda item: item[1], reverse=True))
    
    save_to_file(sorted_word_counts, "output.txt")
    print("Word counts saved to output.txt")
    save_to_csv(sorted_word_counts, "output.csv")
    print("Word counts saved to output.csv")
    generate_word_cloud(sorted_word_counts)
    
    search_word = input("Enter a word to search for its frequency: ").lower()
    print(f"Frequency of '{search_word}': {sorted_word_counts.get(search_word, 0)}")
