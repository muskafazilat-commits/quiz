from flask import Flask, jsonify, render_template, request
import pandas as pd
import os

app = Flask(__name__)

# Helper to load a CSV into flashcard records
def load_csv(path):
    df = pd.read_csv(path, header=None, names=['question', 'answer'])
    return df.to_dict(orient='records')

# Available datasets (id -> metadata)
DATASETS = {
    'world': {
        'path': 'world_history_geography_flashcards.csv',
        'name': 'World History & Geography'
    },
    'us': {
        'path': 'us_government_history_society_flashcards.csv',
        'name': 'US Government / History / Society'
    },
    'math': {
        'path': 'math_statistics_flashcards.csv',
        'name': 'Math & Statistics'
    },
    'econ': {
        'path': 'economics_flashcards.csv',
        'name': 'Economics'
    }
}

# Preload datasets if available
flashcards_cache = {}
for key, meta in DATASETS.items():
    p = meta['path']
    if os.path.exists(p):
        try:
            flashcards_cache[key] = load_csv(p)
        except Exception:
            flashcards_cache[key] = []
    else:
        flashcards_cache[key] = []

@app.route('/api/sets', methods=['GET'])
def get_sets():
    # return list of available datasets with id, name, and count
    result = []
    for key, meta in DATASETS.items():
        result.append({
            'id': key,
            'name': meta['name'],
            'count': len(flashcards_cache.get(key, []))
        })
    return jsonify(result)

@app.route('/api/flashcards', methods=['GET'])
def get_flashcards():
    set_id = request.args.get('set', 'world')
    cards = flashcards_cache.get(set_id, [])
    return jsonify(cards)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)