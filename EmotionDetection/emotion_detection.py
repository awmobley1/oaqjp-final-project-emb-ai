# Update @ 10:15 12/18/25
import requests


def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'

    headers = {
        'grpc-metadata-mm-model-id': 'emotion_aggregated-workflow_lang_en_stock',
        'Content-Type': 'application/json',
    }

    data = {'raw_document': {'text': text_to_analyze}}

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        result = response.json()
        predictions = result.get('emotionPredictions', [])

        if not predictions:
            return {'error': 'No emotion predictions returned'}

        emotions = predictions[0].get('emotion', {})

        anger_score = emotions.get('anger', 0)
        disgust_score = emotions.get('disgust', 0)
        fear_score = emotions.get('fear', 0)
        joy_score = emotions.get('joy', 0)
        sadness_score = emotions.get('sadness', 0)

        emotion_scores = {
            'anger': anger_score,
            'disgust': disgust_score,
            'fear': fear_score,
            'joy': joy_score,
            'sadness': sadness_score,
        }

        dominant_emotion = max(emotion_scores, key=emotion_scores.get)
        emotion_scores['dominant_emotion'] = dominant_emotion

        return emotion_scores

    elif response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None,
        }

    else:
        return {
            'error': f'Request failed with status code {response.status_code}'
        }


# Testing the function with multiple texts
if __name__ == '__main__':
    test_texts = [
        'I am very happy today!',
        'This is so frustrating and annoying.',
        'I feel scared about the upcoming exam.',
        'What a disgusting and terrible experience.',
        'I am feeling quite sad and down.',
        'I love this new technology.',
        'I am so happy I am doing this',
    ]

    for text in test_texts:
        result = emotion_detector(text)
        print(f'Text: {text}')
        print(f'Emotion Scores: {result}')
        print('-' * 40)
