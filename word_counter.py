import re
import sys

def word_freq_count(file_name, top_n):
    try:
        # Open and read the file
        with open(file_name, 'r') as file:
            text = file.read()

        # Use regex to find all words, convert to lower case for case insensitivity
        words = text.lower().split()
        # Create dictionary to store word freq
        word_freq = {}

        for word in words:
            word = re.sub(r'[^a-zA-Z]', '', word)  # Remove punctuation
            if word == "":  # Check if the word is not empty after removing punctuation
                continue

            if word in word_freq:
                word_freq[word] += 1
            else:
                word_freq[word] = 1

        #Sort the words by freq in descending order
        sorted_words = sorted(word_freq.items(), key=lambda x : x[1], reverse=True)

        #Print the top N words with their freq
        print(f"The top {top_n if top_n < len(sorted_words) else len(sorted_words)} words are:") # Handle case when top_n is greater than the number of unique words
        for i, (word, freq) in enumerate(sorted_words[: top_n], 1):
            print(f"{i}. {word} - {freq} times")

    except FileNotFoundError:
        print(f"Error {file_name} not found")
    except Exception as e:
        print(f"Error occured: {e}")


if __name__ == "__main__":
    try:
        if len(sys.argv) != 3:
            print("Usage: python script.py <file_name> <top_n>")
        else:
            file_name = sys.argv[1]
            top_n = int(sys.argv[2])

            if top_n < 1:
                print("Error: top_n must be greater than 1")
            else:
                word_freq_count(file_name, top_n)

    except ValueError:
        print(f"Error top_n var must be integer value")
    except Exception as e:
        print(f"Error occured {e}")