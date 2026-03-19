import requests
from collections import Counter


def get_text(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text


def main():
    words_file = "words.txt"
    url = "https://eng.mipt.ru/why-mipt/"

    text = get_text(url)
    text_words = text.split()
    text_counter = Counter(text_words)

    frequencies = {}

    with open(words_file, "r", encoding="utf-8") as file:
        for line in file:
            word = line.strip()
            if word and word not in frequencies:
                frequencies[word] = text_counter[word]

    print(frequencies)


if __name__ == "__main__":
    main()S
