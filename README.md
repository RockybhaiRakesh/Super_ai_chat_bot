🤖 AI Super Chat Assistant

An interactive chatbot built with Google Gemini API, Streamlit, and SQLite.
It supports long-term memory, image uploads, and a modern chat-style UI with avatars and verified responses — similar to ChatGPT.

✨ Features

💬 Conversational Chat – Natural AI-powered responses using Gemini API.

🧠 Long-term Memory – Stores chat history in a local SQLite database.

🖼️ Image Upload Support – Upload images (JPG/PNG) for AI-based analysis.

👤 User & Bot Avatars – Chat messages styled with profile pictures.

✅ Verified Badge – Bot messages show a verified tick for trust.

🗑️ Clear History Option – Reset conversations anytime via the sidebar.

🎨 Modern UI – Clean, ChatGPT-like interface built with Streamlit + CSS.

🛠️ Tech Stack

Frontend/UI → Streamlit

Backend AI → Google Gemini API

Database → SQLite

Language → Python 3

📂 Project Structure
📁 Sample_chat_bot/
 ┣ 📜 chat_bot.py        # Main chatbot application
 ┣ 📜 chat_memory.db     # SQLite database (created at runtime)
 ┣ 📜 requirements.txt   # Dependencies
 ┗ 📜 README.md          # Project documentation

⚙️ Installation & Setup

Clone the repository

git clone https://github.com/your-username/sample_chat_bot.git
cd sample_chat_bot


Create a virtual environment (optional but recommended)

python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows


Install dependencies

pip install -r requirements.txt


Set your Gemini API key

Get your key from Google AI Studio
.

Add it as an environment variable:

Windows (PowerShell):

setx GEMINI_API_KEY "your_api_key_here"


Linux/Mac (bash/zsh):

export GEMINI_API_KEY="your_api_key_here"


(In the code, you can also paste the key directly — but env vars are safer.)

Run the app

streamlit run chat_bot.py


Open in browser → http://localhost:8501

📸 Screenshots
🖥️ Chat Interface

(User & bot messages with avatars + verified badge)


🚀 Usage

Type a message in the chat input box.

Upload an image from the sidebar (optional).

The chatbot responds with AI-generated text.

Clear history anytime from sidebar settings.

📊 Example Conversation

User: What is the capital of India?
Bot: The capital of India is New Delhi ✅

User: Now tell me the capital of USA.
Bot: The capital of the USA is Washington, D.C. ✅

🔮 Future Improvements

Multi-user login with separate chat histories.

Cloud database (instead of local SQLite).

Voice input + Text-to-Speech output.

Mobile app version with same backend.

📜 License

This project is licensed under the MIT License – feel free to use and modify.