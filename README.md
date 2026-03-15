# Emotion-Based Music Recommendation Web App

This web app captures a live video feed from the user's camera, detects their dominant emotion from a snapshot, and recommends a playlist based on the detected emotion. The app uses Python, Flask, and JavaScript for the front end and back end.

## Prerequisites

- **Python**: Version 3.12 or below
- **Virtual Environment**: Create a virtual environment to manage dependencies

## Setup Instructions

1. **Clone the Repository**
   ```bash
   git clone https://github.com/Irfan-ummar/musicapp-recomendation.git
   cd Emotion-Based-Music-Recommendation

2. **Create a Virtual Environment**
    ```bash
    python3 -m venv venv

3. **Activate the Virtual Environment**

    - Windows: `venv\Scripts\activate`
    - macOS/Linux: `source venv/bin/activate`

4. **Install Required Packages**

    ```bash
    pip install -r requirements.txt

5. **Running the Application**
    - Start the Flask Server

    ```bash
    python app.py

6. **Access the Application**

    - Open your browser and go to [http://localhost:5000](http://localhost:5000) to use the application.

## Project Structure

- `project/`
    - `static/`
        - `style.css`          # Styling for the frontend
        - `main.js`            # JavaScript for video capture functionality
    - `templates/`
        - `index.html`         # Main HTML page for the web app
    - `app.py`                 # Flask app server
    - `requirements.txt`       # List of dependencies
    - `README.md`              # Documentation file

## Features

- **Live Video Feed**: Captures video directly from the user's camera.
- **Emotion Detection**: Detects emotions from a snapshot.
- **Spotify Playlist Recommendation**: Provides a playlist based on the detected emotion.

## License

This project is licensed under the MIT License.