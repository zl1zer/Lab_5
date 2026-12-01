import re

text = input() 
sentences = re.split(r'(?<=[.?!])\s+', text.strip())
sentences = [s for s in sentences if s]
for sentence in sentences:
    print(sentence)
print(f"Предложений в тексте: {len(sentences)}")

