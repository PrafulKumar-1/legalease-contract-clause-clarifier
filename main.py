import nltk
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

from nltk.stem import WordNetLemmatizer
import string

lemmatizer = WordNetLemmatizer()

def LemTokens(tokens):
    return [lemmatizer.lemmatize(token) for token in tokens]

remove_punct_dict = dict((ord(punct), None) for punct in string.punctuation)

def LemNormalize(text):
    return LemTokens(nltk.word_tokenize(text.lower().translate(remove_punct_dict)))

# Sample legal clauses and explanations
legal_data = {
    "Force Majeure": {
        "clause": "Neither party shall be liable for any failure to perform its obligations where such failure is as a result of Acts of Nature (including fire, flood, earthquake, storm, hurricane or other natural disaster), war, invasion, act of foreign enemies, hostilities (whether war is declared or not), civil war, rebellion, revolution, insurrection, military or usurped power or confiscation, terrorist activities, nationalization, government sanction, blockage, embargo, labor dispute, strike, lockout or interruption or failure of electricity or telephone service.",
        "explanation": "This clause protects both parties from liability if they can't fulfill their contractual obligations due to events outside their control, such as natural disasters, war, or strikes."
    },
    "Confidentiality": {
        "clause": "The Receiving Party shall hold the Confidential Information in strict confidence and shall not disclose the Confidential Information to any third party without the Disclosing Party's prior written consent. The Receiving Party shall protect the Confidential Information with the same degree of care that it uses to protect its own confidential information, but in no event less than reasonable care.",
        "explanation": "This clause requires the recipient of confidential information to keep it secret and protect it from unauthorized disclosure."
    },
    "Governing Law": {
        "clause": "This Agreement shall be governed by and construed in accordance with the laws of the State of Delaware, without regard to its conflict of laws principles.",
        "explanation": "This clause specifies that the laws of Delaware will be used to interpret and enforce the agreement."
    },
    "Termination": {
        "clause": "This Agreement may be terminated by either party upon thirty (30) days written notice to the other party.",
        "explanation": "This clause allows either party to end the agreement by giving 30 days' notice."
    },
    "Intellectual Property": {
        "clause": "All intellectual property rights, including but not limited to patents, trademarks, copyrights, and trade secrets, in and to the [Product/Service] shall be owned exclusively by [Company Name].",
        "explanation": "This clause states that the company owns all intellectual property rights related to the product or service."
    }
}

def generate_response(user_query, legal_data):
    """Generates a response to a user query about a legal clause."""

    corpus = [user_query]
    clause_names = []
    for key, value in legal_data.items():
        corpus.append(value["clause"])
        clause_names.append(key)

    TfidfVec = TfidfVectorizer(tokenizer=LemNormalize, stop_words='english')
    tfidf = TfidfVec.fit_transform(corpus)

    vals = cosine_similarity(tfidf[0:1], tfidf[1:])
    idx = vals.argsort()[0][-1]
    flat = vals.flatten()
    flat.sort()
    req_tfidf = flat[-1]

    if(req_tfidf==0):
        return "I am sorry, but I don't understand your question."
    else:
        return legal_data[clause_names[idx]]["explanation"]

# Example usage:
user_question = "What happens if a natural disaster prevents me from fulfilling the contract?"
response = generate_response(user_question, legal_data)
print(f"Question: {user_question}")
print(f"Answer: {response}")

user_question = "What does confidentiality mean in this contract?"
response = generate_response(user_question, legal_data)
print(f"Question: {user_question}")
print(f"Answer: {response}")

user_question = "How can I end this agreement?"
response = generate_response(user_question, legal_data)
print(f"Question: {user_question}")
print(f"Answer: {response}")