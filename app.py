from flask import Flask, render_template, request, jsonify
import cv2
from deepface import DeepFace
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import numpy as np

app = Flask(__name__)

# Spotify Authentication
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id="55d7d755e4964d8bb94b740eec058461",
    client_secret="df493d8fd39749209a76e64ab7f676c7",
    redirect_uri="YOUR_REDIRECT_URI",
    scope="user-library-read playlist-modify-public"
))

@app.route('/')
def index():
    return render_template('index.html')

# Endpoint to capture emotion and recommend music
@app.route('/recommend', methods=['POST'])
def recommend():
    # 1. Capture the image from the request
    image = request.files['image'].read()
    npimg = np.frombuffer(image, np.uint8)
    img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

    try:
        # 2. Detect emotion with enforce_detection=False
        result = DeepFace.analyze(img, actions=['emotion'], enforce_detection=True)

        # Handle the output format (list or dict)
        if isinstance(result, list):
            emotion = result[0]['dominant_emotion']
        else:
            emotion = result['dominant_emotion']

        # 3. Recommend music based on emotion
        playlist_link = recommend_music(emotion)
        
        return jsonify({"emotion": emotion, "playlist": playlist_link})

    except ValueError:
        # Return a message if no face is detected
        return jsonify({"error": "No face detected. Please try again with a clear face photo."})

# Function to get a playlist link based on the emotion
def recommend_music(emotion):
    playlist_dict = {
        "happy": "https://open.spotify.com/playlist/5q8bruCWqDDoDiOMHKFg5M",
        "sad": "https://open.spotify.com/playlist/51hmVNeZVcZQKaSecPoLs0",
        # "relaxed": "https://open.spotify.com/playlist/4DcGWpE23Ow7V6j08rsZ8c",
        # "energetic": "https://open.spotify.com/playlist/15DUMI8qORkFVusKJMjNSK",
        "angry": "https://open.spotify.com/playlist/3p8ejB7BscAVmEdyK7AtXx",
        # "love": "https://open.spotify.com/playlist/5AB5tIUaoGyIsa5U2vY8Z9"
    }
    return playlist_dict.get(emotion, "https://open.spotify.com/playlist/37i9dQZF1DXc7ZYlHsGPhK") 

if __name__ == '__main__':
    app.run(debug=True)
