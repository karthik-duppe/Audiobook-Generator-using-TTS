import os
from flask import Flask, render_template, request, send_from_directory
from gtts import gTTS
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = r"C:\Users\karth\OneDrive\Desktop\mini project\templates"
STATIC_DIR = os.path.join(BASE_DIR, 'static')
app = Flask(__name__, template_folder=TEMPLATE_DIR, static_folder=STATIC_DIR)
AUDIO_FOLDER = os.path.join(STATIC_DIR, 'audio')

os.makedirs(AUDIO_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        text = request.form.get('text', '').strip()
        if not text:
            return render_template('index.html', message="Please enter some text.")
        filename = f"audiobook_{datetime.now().strftime('%Y%m%d%H%M%S')}.mp3"
        filepath = os.path.join(AUDIO_FOLDER, filename)
        tts = gTTS(text=text, lang='en')
        tts.save(filepath)
        return render_template('index.html', audio_file=filename)
    return render_template('index.html')

@app.route('/audio/<filename>')
def get_audio(filename):
    return send_from_directory(AUDIO_FOLDER, filename)

if __name__ == '__main__':
    print(BASE_DIR)
    print(TEMPLATE_DIR)
    print(STATIC_DIR)
    app.run(debug=True)
