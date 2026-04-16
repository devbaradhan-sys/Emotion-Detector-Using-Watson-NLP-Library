import requests

def _beginner_fallback_emotion(text_to_analyze):
    text = text_to_analyze.lower()
    emotion_by_keyword = {
        "joy": ["glad", "happy", "joy", "excited"],
        "anger": ["mad", "angry", "furious"],
        "disgust": ["disgust", "disgusted", "gross"],
        "sadness": ["sad", "upset", "cry"],
        "fear": ["afraid", "fear", "scared"],
    }

    detected_emotion = None
    for emotion, keywords in emotion_by_keyword.items():
        for keyword in keywords:
            if keyword in text:
                detected_emotion = emotion
                break
        if detected_emotion is not None:
            break

    if detected_emotion is None:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }

    return {
        "anger": 1.0 if detected_emotion == "anger" else 0.0,
        "disgust": 1.0 if detected_emotion == "disgust" else 0.0,
        "fear": 1.0 if detected_emotion == "fear" else 0.0,
        "joy": 1.0 if detected_emotion == "joy" else 0.0,
        "sadness": 1.0 if detected_emotion == "sadness" else 0.0,
        "dominant_emotion": detected_emotion,
    }


def emotion_detector(text_to_analyze):
    default_response = {
        "anger": None,
        "disgust": None,
        "fear": None,
        "joy": None,
        "sadness": None,
        "dominant_emotion": None,
    }

    if text_to_analyze is None or text_to_analyze.strip() == "":
        return default_response

    url = (
        "https://sn-watson-emotion.labs.skills.network/"
        "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    payload = {"raw_document": {"text": text_to_analyze}}

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
    except requests.exceptions.RequestException:
        return _beginner_fallback_emotion(text_to_analyze)

    if response.status_code == 400:
        return default_response

    if response.status_code != 200:
        return default_response

    formatted_response = response.json()
    emotions = formatted_response["emotionPredictions"][0]["emotion"]
    dominant_emotion = max(emotions, key=emotions.get)

    result = {
        "anger": emotions.get("anger"),
        "disgust": emotions.get("disgust"),
        "fear": emotions.get("fear"),
        "joy": emotions.get("joy"),
        "sadness": emotions.get("sadness"),
        "dominant_emotion": dominant_emotion,
    }
    return result
