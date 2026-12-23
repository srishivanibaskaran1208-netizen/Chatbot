# 💬 AI Chatbot

A web chatbot built with Python, Streamlit and Google Gemini.

**[Try the live app](https://chatbot-hwsxo56m8uek3c8hpts8c9.streamlit.app)**

## Features

- Replies appear as they are generated
- Remembers the context of each conversation
- Start new chats and reopen earlier ones from the sidebar
- Shows an error message if a reply fails

## Tech stack

- Python
- Streamlit
- Google Gen AI SDK (`gemini-3.5-flash-lite`)

## Project structure

```text
├── chat.py            # Chatbot application
├── requirements.txt   # Python packages
└── README.md
```

## Run locally

1. Clone the repository and open its folder.

   ```bash
   git clone https://github.com/srishivanibaskaran1208-netizen/Chatbot.git
   cd Chatbot
   ```

2. Install the packages.

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Get an API key from [Google AI Studio](https://aistudio.google.com/apikey) and set it.

   Windows PowerShell:

   ```powershell
   $env:GEMINI_API_KEY="your-api-key"
   ```

   macOS or Linux:

   ```bash
   export GEMINI_API_KEY="your-api-key"
   ```

4. Start the app.

   ```bash
   python -m streamlit run chat.py
   ```

## Deploy

On [Streamlit Community Cloud](https://share.streamlit.io), create an app from this repository with `chat.py` as the main file. Add your key under **Secrets**:

```toml
GEMINI_API_KEY = "your-api-key"
```

Never commit your API key to GitHub.

## Limitations

Chat history lasts only for the current browser session. It is cleared when the page is refreshed or closed.
