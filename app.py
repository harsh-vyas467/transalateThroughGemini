from flask import Flask, request, render_template
from langchain_google_genai import ChatGoogleGenerativeAI

# Hardcode your Gemini API key here
GEMINI_API_KEY = "AIzaSyCy6QJ5QxMrKr8ddIvqe-NCP8QgPtJM3K4"

# Initialize Flask app
app = Flask(__name__)

# List of supported languages
supported_languages = {
    'English': 'en',
    'Spanish': 'es',
    'French': 'fr',
    'German': 'de',
    'Chinese (Simplified)': 'zh-CN',
    'Korean': 'ko',
    'Russian': 'ru',
    'Portuguese': 'pt'
}

# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(model="models/gemini-1.5-flash-latest", google_api_key=GEMINI_API_KEY)

def translate_with_gemini(text, target_language):
    """Translate text using Gemini."""
    prompt = f"Translate the following Japanese text into {target_language}:\n{text}"
    response = llm.invoke(prompt)
    return response.content

@app.route("/", methods=["GET", "POST"])
def index():
    translated_text = ""
    if request.method == "POST":
        input_text = request.form.get("input_text")
        target_lang_code = request.form.get("language")

        # Reverse lookup to get full language name
        lang_name_map = {v: k for k, v in supported_languages.items()}
        target_language_name = lang_name_map.get(target_lang_code, "English")

        translated_text = translate_with_gemini(input_text, target_language_name)

    return render_template(
        "translate_form.html",
        languages=supported_languages,
        translated_text=translated_text
    )

if __name__ == "__main__":
    app.run(debug=True)
