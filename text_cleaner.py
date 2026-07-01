import nltk
import string
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

def clean_text(text):
    text = text.lower()
    words = word_tokenize(text)
    stop_words = list(stopwords.words('english'))
    punctuation = list(string.punctuation)
    cleaning_data = stop_words + punctuation

    cleaned_words = [i for i in words if i not in cleaning_data]
    wl = WordNetLemmatizer()
    op = [wl.lemmatize(i) for i in cleaned_words]
    return ' '.join(op)

# ip = input("Enter the text to clean: ")
# output = clean_text(ip)
#
# print("\n \n")
# print("Original text: \n \n", ip)
# print("Cleaned text: \n \n", output)

