import json
import re
import sys

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def ensure_nltk_data():
    """Download required NLTK corpora on first run (quiet, idempotent)."""
    packages = [
        ("tokenizers/punkt", "punkt"),
        ("tokenizers/punkt_tab", "punkt_tab"),
        ("corpora/stopwords", "stopwords"),
        ("corpora/wordnet", "wordnet"),
        ("corpora/omw-1.4", "omw-1.4"),
    ]
    for path, name in packages:
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(name, quiet=True)


class FAQChatbot:
    """A lightweight retrieval-based FAQ chatbot using TF-IDF + cosine similarity."""

    # Below this similarity score, we consider the match "not confident enough"
    CONFIDENCE_THRESHOLD = 0.25

    def __init__(self, faq_path: str):
        ensure_nltk_data()
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words("english"))

        with open(faq_path, "r", encoding="utf-8") as f:
            self.faqs = json.load(f)

        self.questions = [item["question"] for item in self.faqs]
        self.answers = [item["answer"] for item in self.faqs]

        # Preprocess all FAQ questions up front
        self.processed_questions = [self._preprocess(q) for q in self.questions]

        # Build the TF-IDF vector space over the FAQ questions
        self.vectorizer = TfidfVectorizer()
        self.question_vectors = self.vectorizer.fit_transform(self.processed_questions)

    def _preprocess(self, text: str) -> str:
        """Clean, tokenize, remove stopwords, and lemmatize input text."""
        text = text.lower()
        text = re.sub(r"[^a-z0-9\s]", " ", text)  # strip punctuation
        tokens = word_tokenize(text)
        tokens = [
            self.lemmatizer.lemmatize(tok)
            for tok in tokens
            if tok not in self.stop_words and tok.strip()
        ]
        return " ".join(tokens)

    def get_response(self, user_query: str):
        """
        Match the user's query against known FAQs.

        Returns:
            (answer: str, score: float, matched_question: str)
        """
        processed_query = self._preprocess(user_query)

        if not processed_query.strip():
            return (
                "I didn't catch a real question there — could you rephrase it?",
                0.0,
                None,
            )

        query_vector = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vector, self.question_vectors)[0]

        best_idx = similarities.argmax()
        best_score = similarities[best_idx]

        if best_score < self.CONFIDENCE_THRESHOLD:
            return (
                "I'm not confident I have an answer for that. Could you rephrase, "
                "or ask something related to the CodeAlpha internship (tasks, "
                "certificates, submission, deadlines, etc.)?",
                float(best_score),
                None,
            )

        return self.answers[best_idx], float(best_score), self.questions[best_idx]

    def top_matches(self, user_query: str, k: int = 3):
        """Return the top-k (question, answer, score) matches, for debugging/UI."""
        processed_query = self._preprocess(user_query)
        query_vector = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vector, self.question_vectors)[0]
        ranked = sorted(
            zip(self.questions, self.answers, similarities),
            key=lambda x: x[2],
            reverse=True,
        )
        return ranked[:k]


def run_cli():
    print("=" * 60)
    print(" CodeAlpha FAQ Chatbot  (type 'quit' or 'exit' to stop)")
    print("=" * 60)
    bot = FAQChatbot("faqs.json")
    print("Bot: Hi! Ask me anything about the CodeAlpha internship.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break

        if user_input.lower() in {"quit", "exit", "bye"}:
            print("Bot: Goodbye!")
            break
        if not user_input:
            continue

        answer, score, matched_q = bot.get_response(user_input)
        print(f"Bot: {answer}")
        if matched_q:
            print(f"     (matched: \"{matched_q}\" · confidence {score:.2f})")
        print()


if __name__ == "__main__":
    run_cli()
