from flask import Flask, request, jsonify, render_template
import nltk
from nltk.corpus import wordnet

app = Flask(__name__)

# Make sure wordnet is downloaded (run once)
nltk.download('wordnet', quiet=True)

def get_meanings(word):
    synsets = wordnet.synsets(word)
    if not synsets:
        return ["No meanings found."]
    results = []
    for syn in synsets:
        results.append(f"({syn.pos()}) {syn.definition()}")
    return results

@app.route('/')
def index():
    # Serve your main HTML page (you will place your HTML here or in templates folder)
    return render_template('index.html')


@app.route('/about')
def indx():
    # Serve your main HTML page (you will place your HTML here or in templates folder)
    return render_template('aboutus.html')


@app.route('/meanings', methods=['POST'])
def meanings():
    data = request.get_json()
    word = data.get('word', '').strip()
    if not word:
        return jsonify({'error': 'No word provided'}), 400
    meanings = get_meanings(word)
    return jsonify({'meanings': meanings})

if __name__ == "__main__":
    app.run(debug=True)
