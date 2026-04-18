from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

print("--- Text Summarization Tool ---")
text = input("Bhai, bada paragraph yahan paste kar: ")

# Summarizer setup
parser = PlaintextParser.from_string(text, Tokenizer("english"))
summarizer = LsaSummarizer()

# Summary generate karo (sirf 2 sentences mein)
summary = summarizer(parser.document, 2) 

print("\n--- Chota Summary ---")
for sentence in summary:
    print(sentence)