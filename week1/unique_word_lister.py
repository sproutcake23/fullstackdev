import re

def process_words(sentence: str):
    words = re.findall(r"[a-z']+", sentence.lower())
    return sorted(set(words))

print("Unique word lister")
sent = input("Enter the sentence...... :")
if not sent.strip():
    print("Enter something mann")
else:
    print(process_words(sent))
