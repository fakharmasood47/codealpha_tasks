# CodeAlpha_FAQChatbot

**Task 2 — Chatbot for FAQs**
AI Internship, CodeAlpha

## What it does

A retrieval-based FAQ chatbot. It preprocesses text with NLTK (tokenizing,
stopword removal, lemmatization), represents FAQ questions as TF-IDF
vectors, and matches a user's typed question to the most similar known FAQ
using **cosine similarity**. Comes with both a terminal chat mode and a
browser-based chat UI (Flask).

## Features (mapped to task requirements)

- ✅ FAQ dataset (`faqs.json`) — 12 Q&A pairs about the CodeAlpha internship
- ✅ NLP preprocessing with NLTK: lowercasing, punctuation stripping,
  tokenization, stopword removal, lemmatization
- ✅ Matching via **TF-IDF + cosine similarity** (scikit-learn)
- ✅ Confidence threshold — if nothing matches well, the bot admits it
  instead of guessing
- ✅ **Bonus:** Simple chat UI (Flask + HTML/CSS/JS) with quick-reply chips

## Project structure

```
CodeAlpha_FAQChatbot/
├── faqs.json           # FAQ dataset (edit this to change the bot's topic)
├── chatbot.py           # Core NLP + matching engine, also runnable as a CLI
├── app.py                # Flask server for the web chat UI
├── templates/
│   └── index.html        # Chat UI
├── requirements.txt
└── README.md
```

## How to run it

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

NLTK corpora (`punkt`, `stopwords`, `wordnet`) are downloaded automatically
on first run.

### 2. Option A — Terminal chatbot

```bash
python chatbot.py
```

```
Bot: Hi! Ask me anything about the CodeAlpha internship.

You: how many tasks do I need to complete?
Bot: You need to complete a minimum of 2 or 3 tasks from your domain's
     task list to be eligible for the completion certificate.
     (matched: "How many tasks do I need to complete?" · confidence 0.87)
```

### 2. Option B — Web chat UI

```bash
python app.py
```

Then open **http://localhost:5000** in your browser.

## How the matching works

1. **Preprocess**: lowercase → strip punctuation → tokenize → remove
   stopwords → lemmatize (e.g. "tasks" → "task", "submitting" → "submit").
2. **Vectorize**: all FAQ questions are turned into TF-IDF vectors when the
   bot starts up.
3. **Match**: the user's (also preprocessed) query is vectorized the same
   way, and compared against every FAQ question using cosine similarity.
4. **Respond**: the highest-scoring FAQ's answer is returned — unless the
   best score is below a confidence threshold (0.25), in which case the bot
   says it isn't sure rather than returning a poor match.

## Customizing for a different topic

Just edit `faqs.json` with your own question/answer pairs — the bot works
for any domain (product support, a course, a store's shipping policy,
etc.), no code changes needed.

## Demo script (for your LinkedIn video)

1. Launch `python app.py`, open the chat UI.
2. Ask a question that closely matches an FAQ (e.g. "will I get a
   certificate?") — show the high-confidence match.
3. Ask a paraphrased version (e.g. "do interns get certified?") — show it
   still matches correctly, demonstrating the NLP similarity matching.
4. Ask something unrelated (e.g. "what's the weather?") — show the bot's
   fallback response instead of a wrong answer.
