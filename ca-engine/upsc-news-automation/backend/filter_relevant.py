import requests
from config import MODEL_API

def classify_article(article_text):

    prompt = f"""
    You are a UPSC expert.

    Classify this news as:
    - Highly Relevant
    - Moderately Relevant
    - Not Relevant

    News:
    {article_text}

    Return only: Highly / Moderate / Not Relevant
    """

    response = requests.post(
        MODEL_API,
        json={"prompt": prompt}
    )

    result = response.json()

    return result["output"]