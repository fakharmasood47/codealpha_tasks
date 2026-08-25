# CodeAlpha_LanguageTranslator

**Task 1 — Language Translation Tool**
AI Internship, CodeAlpha

## What it does

A browser-based translation tool. Type text, choose a source and target
language, and get an instant translation — plus text-to-speech playback and
a one-click copy button.

## Features (mapped to task requirements)

- ✅ UI to enter text and select source & target languages
- ✅ Sends text to a translation API (MyMemory Translation API) and displays the response
- ✅ Translated text displayed clearly on screen
- ✅ **Bonus:** Copy-to-clipboard button
- ✅ **Bonus:** Text-to-speech for both input and output (via the browser's
  built-in Web Speech API)
- ✅ Swap-languages button, live character counter, keyboard shortcut
  (Ctrl/Cmd + Enter to translate)

## Why MyMemory instead of Google Translate API

Google Translate API and Microsoft Translator both require a billing-enabled
cloud account and a paid/metered API key. To keep this project runnable by
anyone with zero setup and no cost, it uses the **MyMemory Translation API**
(https://mymemory.translated.net), which is free and keyless for
moderate use. The code is written so swapping in Google/Microsoft's API
later is a small change — see "Switching providers" below.

## How to run it

No build step, no dependencies. Just open the file in a browser:

```
open index.html
```

or double-click `index.html`, or serve it locally:

```
python3 -m http.server 8000
# then visit http://localhost:8000
```

It needs an internet connection (to call the translation API).

## Project structure

```
CodeAlpha_LanguageTranslator/
├── index.html   # UI + logic (HTML/CSS/JS, single file)
└── README.md
```

## Switching providers (optional, for Google/Microsoft API)

Replace the `translate()` function's `fetch` call in `index.html` with a call
to your provider of choice, e.g. for Google Cloud Translation:

```js
const res = await fetch(`https://translation.googleapis.com/language/translate/v2?key=${API_KEY}`, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({ q: text, source: src, target: tgt, format: 'text' })
});
const data = await res.json();
output.value = data.data.translations[0].translatedText;
```

You'd need an API key from Google Cloud Console with the Cloud Translation
API enabled and billing set up.

## Demo script (for your LinkedIn video)

1. Show the empty UI, explain the source/target dropdowns.
2. Type a sentence in English, translate to Urdu (or any language).
3. Click "Listen" to hear it read aloud.
4. Click "Copy" and paste it somewhere to show it worked.
5. Click the swap button to reverse the translation direction.
