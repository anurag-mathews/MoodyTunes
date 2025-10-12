from flask import Flask, render_template, request
from integrations.gemini_engine import gemini_engine
from integrations.get_audio import search_song

app = Flask(__name__)

@app.route('/base')
def base():
    return render_template('base.html')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/getEmotionSong', methods=['POST'])
def get_emotion_song():
    # Handle the POST request for emotion song analysis
    photo_data = request.form.get('photo')
    song_response = gemini_engine(photo_data)  # Call the function from integrations/gemini_engine.py
    song_title=song_response[0]
    artist=song_response[1]
    track_id = search_song(song_title, artist)
    print(track_id)

    return render_template('result.html', song_title=song_title, artist=artist, track_id=track_id)