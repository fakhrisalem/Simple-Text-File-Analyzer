import string

FILENAME = "input.txt"
TOP_WORDS_COUNT = 5

def analyze_text(file_path):
    
    try:
        with open(file_path, 'r') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
        return

    line_count = len(content.splitlines())
    
    translator = str.maketrans('', '', string.punctuation)
    cleaned_content = content.lower().translate(translator)
    
    words = cleaned_content.split()
    word_count = len(words)
    
    word_freq = {}
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1
        
    sorted_freq = sorted(word_freq.items(), key=lambda item: item[1], reverse=True)
    
    print("--- Text Analysis Report ---")
    print(f"Total Lines: {line_count}")
    print(f"Total Words: {word_count}")
    print(f"\n--- Top {TOP_WORDS_COUNT} Most Frequent Words ---")
    
    for word, count in sorted_freq[:TOP_WORDS_COUNT]:
        print(f"{word}: {count} times")

if __name__ == "__main__":
    analyze_text(FILENAME)