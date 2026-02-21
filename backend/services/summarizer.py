import nltk
from nltk.tokenize import sent_tokenize

nltk.download('punkt')

def summarize_text(text, max_sentences=2):

    sentences = sent_tokenize(text)

    if len(sentences) <= max_sentences:
        return text

    return " ".join(sentences[:max_sentences])
def summarize_text(text):

    words = text.split()

    if len(words) <= 20:
        return text

    return " ".join(words[:20]) + "..."
