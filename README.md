# YouTube Chatbot

A small retrieval-augmented chatbot that answers questions using a YouTube video's English transcript and OpenAI models.

## Setup

1. Use Python 3.10 or newer and install the dependencies:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and set your `OPENAI_API_KEY` in `.env`. Never commit `.env` or share its contents.

3. Run the chatbot:

   ```powershell
   python generation.py
   ```

The video ID is currently set in `indexing.py`. The video must have an English transcript available.
