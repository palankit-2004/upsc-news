import requests
from config import MODEL_API

def generate_notes(article):

    prompt = f"""
    Convert the following news into:

    1. Why in news
    2. Background
    3. 10-15 bullet pointers (2-3 lines each)
    4. Static linkage
    5. Prelims angle
    6. Mains angle
    7. 5 MCQs

    News:
    {article['title']}
    {article['summary']}
    """

    response = requests.post(
        MODEL_API,
        json={"prompt": prompt}
    )

    return response.json()["output"]