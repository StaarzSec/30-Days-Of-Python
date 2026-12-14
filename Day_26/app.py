import os
import re
from collections import Counter

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0


def analyse_text(text):
    words = re.findall(r"[A-Za-z']+", text)
    lower_words = [w.lower() for w in words]
    sentences = [s for s in re.split(r'[.!?]+', text) if s.strip()]
    return {
        'characters': len(text),
        'characters_no_spaces': len(re.sub(r'\s', '', text)),
        'words': len(words),
        'unique_words': len(set(lower_words)),
        'sentences': len(sentences),
        'lines': len(text.splitlines()),
        'average_word_length': round(sum(len(w) for w in words) / len(words), 2) if words else 0,
        'longest_word': max(words, key=len) if words else '',
        'most_frequent_words': Counter(lower_words).most_common(10),
    }


@app.route('/')
def home():
    techs = ['HTML', 'CSS', 'Flask', 'Python']
    name = '30 Days Of Python Programming'
    return render_template('home.html', techs=techs, name=name, title='Home')


@app.route('/about')
def about():
    name = '30 Days Of Python Programming'
    return render_template('about.html', name=name, title='About Us')


@app.route('/post', methods=['GET', 'POST'])
def post():
    name = 'Text Analyzer'
    if request.method == 'GET':
        return render_template('post.html', name=name, title=name)
    content = request.form.get('content', '')
    if not content.strip():
        return render_template('post.html', name=name, title=name, error='Please enter a text.')
    return render_template('result.html', title='Result', content=content,
                           result=analyse_text(content))


@app.route('/result')
def result():
    return redirect(url_for('post'))


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='127.0.0.1', port=port)
