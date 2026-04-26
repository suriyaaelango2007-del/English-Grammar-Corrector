### 📝 English Grammar Corrector (Gradio + OpenAI)

A simple Gradio web app that fixes grammar, spelling, and punctuation using the OpenAI API.  
You can optionally get concise explanations of the changes made.

## ✨ Features

- Instant grammar/spelling/punctuation correction
- Optional explanations for key changes
- Clean Gradio UI with examples
- Keeps the original meaning/style as much as possible
- Easy to run locally

## 🚀 Quick Start

### 1) Prerequisites
- Python 3.9+
- An OpenAI API key: create one in your OpenAI account dashboard

### 2) Clone and install
```bash
git clone <your-repo-url>.git
cd <your-repo-folder>

# (Optional) Create and activate a virtual env
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install deps
pip install -r requirements.txt
```
> If you don’t have a `requirements.txt`, you can generate one like this:
> ```bash
> pip install gradio python-dotenv openai
> pip freeze > requirements.txt
> ```

### 3) Configure environment
Create a `.env` file in the project root:
```bash
# .env
OPENAI_API_KEY=sk-your-key-here
```

### 4) Run the app
```bash
python app.py
```
By default Gradio launches at `http://127.0.0.1:7860/`.
If you used `demo.launch(share=True)`, it will also print a public share URL in the console.

---

## 🧠 How it works

- Loads `OPENAI_API_KEY` from `.env` using `python-dotenv`
- Initializes the OpenAI client with `OpenAI(api_key=...)`
- Builds a prompt that either:
  - returns only corrected text, or
  - returns corrected text **plus** explanations
- Calls `client.chat.completions.create(...)` (with `gpt-3.5-turbo` in the sample code)
- Displays the result in a Gradio `Textbox`

> 💡 **Model note:** You can change the model via the `model=` parameter. Ensure the model you choose is available to your account.

---

## 🧩 Project Structure

```
.
├── app.py                # The code that launches the Gradio app (your file)
├── .env                  # Holds OPENAI_API_KEY (do NOT commit to Git)
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

---

## ⚙️ Configuration & Customization

- **Model**: Update the `model="gpt-3.5-turbo"` line to another model if desired.
- **Temperature**: Tweak `temperature=0.3` for more/less deterministic output.
- **Max tokens**: Adjust `max_tokens=1000` if your inputs/outputs are longer.
- **Default explanations**: Change the default of `show_explanations=True` in the UI.

Example (change model & temperature):
```python
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[...],
    temperature=0.2,
    max_tokens=800,
)
```

---

## 🧪 Example Inputs

- `i goes to the store yesterday and buyed some apple.`
- `She dont like coffee, but he do.`
- `The book who I read was very interesting.`

---

## 🔐 Security & Privacy

- **Never commit** your `.env` with real keys. Add `.env` to `.gitignore`.
- Inputs are sent to OpenAI for processing—avoid pasting sensitive data.
- Handle errors gracefully; the app already shows a friendly message if the key is missing.

Add this to your `.gitignore` (recommended):
```
.env
.venv/
__pycache__/
```

---

## 🛠️ Troubleshooting

- **“OpenAI API key not found”**  
  Ensure `.env` exists and `OPENAI_API_KEY` is set. Restart the app after edits.

- **Port already in use (7860)**  
  Change `server_port` in `demo.launch(...)` or stop the other process.

- **Rate limits / API errors**  
  Try again after a pause. You can also reduce frequency or request size.

- **Gradio not opening in browser**  
  Copy the printed URL and open it manually. If using WSL/containers, make sure ports are forwarded.

---

## 📦 Requirements

A minimal `requirements.txt`:
```
openai>=1.0.0
gradio>=4.0.0
python-dotenv>=1.0.0
```
*(Versions are flexible; align with your environment.)*

---



## 🙌 Acknowledgements

- Gradio for the UI framework
- OpenAI Python SDK for API access

