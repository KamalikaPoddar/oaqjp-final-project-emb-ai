"""Flask web application that serves the emotion detection feature."""
from flask import Flask, request, render_template
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route('/')
def render_index_page():
    """Render the home page with the input form.

    Returns:
        str: The rendered index.html template.
    """
    return render_template('index.html')


@app.route('/emotionDetector')
def emotion_detector_route():
    """Run emotion detection on the text passed in the query string.

    Returns:
        str: A sentence with the emotion scores and the dominant emotion,
        or an error message when the input is blank or invalid.
    """
    text_to_analyze = request.args.get('textToAnalyze')
    result = emotion_detector(text_to_analyze)

    if result['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    return (
        f"For the given statement, the system response is 'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, 'fear': {result['fear']}, "
        f"'joy': {result['joy']} and 'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
