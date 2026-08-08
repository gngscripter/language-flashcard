# Language Flashcards

A simple desktop app for practicing vocabulary across languages. Type a word or phrase, translate it, and hear it spoken aloud — built with Python's Tkinter for the interface, Google Translate for translation, and Google Text-to-Speech for audio.

## Features

- **Language selection** — choose your source language and the language you want to study
- **Instant translation** — translate any word or phrase between 9 supported languages
- **Text-to-speech playback** — hear the translated word pronounced aloud
- **Auto-detect** — let the app detect your source language automatically

## Supported Languages

English, French, Spanish, German, Italian, Japanese, Korean, Chinese (Simplified), Chinese (Traditional)

## Requirements

- Python 3.7+
- macOS (audio playback currently uses `afplay`, a macOS-only command)

### Python packages

```bash
pip install googletrans==4.0.0-rc1 gTTS
```

> **Note:** `googletrans` can be unreliable due to changes in Google's internal APIs. If you run into errors, try `pip install googletrans==4.0.0-rc1` specifically, or consider swapping in the `deep-translator` package as a more stable alternative.

## Installation

1. Clone or download this repository
2. Install the dependencies above
3. Run the app:

```bash
python flashcards.py
```

## Usage

1. **Select languages** — pick your own language and the language you want flashcards in, then click **Start Flashcards**
2. **Enter a word or phrase** — type it into the text box
3. **Translate** — click **Translate** to see the result in a popup (it will also be read aloud automatically)
4. **Voice** — click **Voice** at any time to hear the current text in the entry box read aloud

## Known Limitations

- Audio playback only works on **macOS** since it calls `afplay` directly. To support Windows or Linux, swap this out for a cross-platform player such as `playsound` or `pygame.mixer`.
- The **Voice** button always speaks with an English (`en`) accent regardless of the target language — worth updating to use the target language code for more accurate pronunciation.
- `googletrans` is an unofficial, reverse-engineered library and can break without warning if Google changes its translation API.
- No error handling around empty input or failed network/translation requests — the app will raise an exception rather than showing a friendly message.

## Possible Improvements

- Cross-platform audio playback
- Save flashcards for repeated review / spaced repetition
- Match TTS language to the target language
- Graceful error messages for network failures or empty fields

## License

MIT
