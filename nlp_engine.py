import string
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words("english"))

def preprocess_text(text):

    if not text.strip():
        return ""

    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))

    tokens = word_tokenize(text)

    processed = []

    for word in tokens:
        if word not in stop_words and word.isalpha() and len(word) > 2:
            lemma = lemmatizer.lemmatize(word)
            processed.append(lemma)

    return " ".join(processed)