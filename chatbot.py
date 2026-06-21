"""
╔══════════════════════════════════════════════════════════╗
║   Fighter Jets FAQ Chatbot — NLP Engine                  ║
║   CodeAlpha Internship Project                           ║
║   Tech: TF-IDF + Cosine Similarity (No external libs)    ║
╚══════════════════════════════════════════════════════════╝
"""

import json
import math
import string
from collections import Counter

# ─────────────────────────────────────────
#  STEP 1: Load FAQ Data
# ─────────────────────────────────────────
def load_faqs(filepath="faqs.json"):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


# ─────────────────────────────────────────
#  STEP 2: NLP Preprocessing
# ─────────────────────────────────────────
STOPWORDS = {
    "i", "me", "my", "we", "our", "you", "your", "he", "she", "it", "they",
    "is", "are", "was", "were", "be", "been", "being", "have", "has", "had",
    "do", "does", "did", "will", "would", "shall", "should", "may", "might",
    "can", "could", "a", "an", "the", "and", "but", "or", "if", "in", "on",
    "at", "to", "for", "of", "with", "by", "from", "as", "into", "about",
    "what", "how", "when", "where", "who", "which", "this", "that", "there",
    "its", "am", "so", "than", "then", "too", "also", "just", "up", "do",
    "tell", "me", "give", "explain", "describe", "mean", "means"
}

def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    tokens = text.split()
    tokens = [t for t in tokens if t not in STOPWORDS and len(t) > 1]
    return tokens

def simple_stem(word):
    suffixes = ["ing", "tion", "ness", "ment", "ed", "er", "ly", "ion", "est", "ers", "ings"]
    for suffix in suffixes:
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            return word[:-len(suffix)]
    return word

def preprocess_full(text):
    return [simple_stem(t) for t in preprocess(text)]


# ─────────────────────────────────────────
#  STEP 3: TF-IDF Vectorizer
# ─────────────────────────────────────────
class TFIDFVectorizer:
    def __init__(self):
        self.vocabulary = {}
        self.idf_values = {}

    def fit(self, documents):
        N = len(documents)
        doc_freq = Counter()
        for doc in documents:
            for term in set(doc):
                doc_freq[term] += 1
        all_terms = sorted(doc_freq.keys())
        self.vocabulary = {term: i for i, term in enumerate(all_terms)}
        for term, df in doc_freq.items():
            self.idf_values[term] = math.log((N + 1) / (df + 1)) + 1

    def transform(self, document):
        if not document:
            return {}
        tf = Counter(document)
        total = len(document)
        vector = {}
        for term, count in tf.items():
            if term in self.vocabulary:
                vector[term] = (count / total) * self.idf_values.get(term, 1.0)
        return vector


# ─────────────────────────────────────────
#  STEP 4: Cosine Similarity
# ─────────────────────────────────────────
def cosine_similarity(vec1, vec2):
    if not vec1 or not vec2:
        return 0.0
    dot = sum(vec1.get(k, 0) * vec2.get(k, 0) for k in vec1)
    mag1 = math.sqrt(sum(v ** 2 for v in vec1.values()))
    mag2 = math.sqrt(sum(v ** 2 for v in vec2.values()))
    if mag1 == 0 or mag2 == 0:
        return 0.0
    return dot / (mag1 * mag2)


# ─────────────────────────────────────────
#  STEP 5: Main Chatbot Class
# ─────────────────────────────────────────
class FighterJetChatbot:
    THRESHOLD = 0.08

    def __init__(self, faq_file="faqs.json"):
        print("\n✈️  Loading Fighter Jets FAQ Chatbot...")
        self.faqs = load_faqs(faq_file)
        self._build_index()
        print(f"✅ {len(self.faqs)} FAQs loaded!\n")

    def _build_index(self):
        # Preprocess questions + answers both for better matching
        self.faq_tokens = [
            preprocess_full(f["question"] + " " + f["answer"][:100])
            for f in self.faqs
        ]
        self.vectorizer = TFIDFVectorizer()
        self.vectorizer.fit(self.faq_tokens)
        self.faq_vectors = [self.vectorizer.transform(t) for t in self.faq_tokens]

    def get_response(self, user_input):
        tokens = preprocess_full(user_input)
        if not tokens:
            return "Please ask a question about fighter jets.", 0.0, None

        user_vec = self.vectorizer.transform(tokens)
        scores = [cosine_similarity(user_vec, fv) for fv in self.faq_vectors]
        best_idx = max(range(len(scores)), key=lambda i: scores[i])
        best_score = scores[best_idx]

        if best_score < self.THRESHOLD:
            return (
                "🤔 I couldn't find a relevant answer. Try asking about speed, weapons, stealth, specific jets like F-22 or Rafale, or pilot training!",
                best_score, None
            )

        return self.faqs[best_idx]["answer"], best_score, self.faqs[best_idx]["question"]


# ─────────────────────────────────────────
#  STEP 6: Terminal Mode
# ─────────────────────────────────────────
def run_terminal():
    bot = FighterJetChatbot()
    print("=" * 55)
    print("   ✈️  Fighter Jets FAQ Chatbot")
    print("=" * 55)
    print("   Ask anything about fighter jets!")
    print("   Type 'list' to see all topics.")
    print("   Type 'quit' to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ("quit", "exit"):
                print("\nBot: Blue skies! 🛩️\n")
                break
            if user_input.lower() == "list":
                categories = set(f["category"] for f in bot.faqs)
                print(f"\nBot: Topics available: {', '.join(categories)}\n")
                continue
            answer, score, matched = bot.get_response(user_input)
            print(f"\nBot: {answer}")
            if matched:
                print(f"     [Matched: '{matched[:50]}...' | {score:.0%} similarity]")
            print()
        except KeyboardInterrupt:
            print("\n\nBot: Goodbye! ✈️\n")
            break

if __name__ == "__main__":
    run_terminal()