from openai import OpenAI
from src.utils.settings import settings
import requests
from fastapi import HTTPException

client = OpenAI(api_key=settings.OPENAI_API_KEY)


def agent(user_prompt: str):
    """
    after completing the development of prompt manger we wil fix this
    currently we will use hardcoded prompt

    url = "http://127.0.0.1:8081/prompt/get-prompt/18b348ff-0879-47b8-b60a-30d4f2983c7d"

    try:
        response = requests.get(url, timeout=5)
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=503, detail=f"Prompt service unavailable: {e}")

    if response.status_code != 200:
        raise HTTPException(
            status_code=502,
            detail=f"Failed to fetch prompt: {response.status_code} - {response.text}",
        )

    data = response.json()
    print("-----------**LOG: PROMPT-RETRIEVED**------------", end="\n\n")
    print(data)
    print("------------------------------------------------", end="\n\n")

    SYSTEM_PROMPT = data.get("prompt")
    """
    SYSTEM_PROMPT = """
        You are an expert document summarization assistant.
        Analyze the provided document text carefully.

        Requirements:   
        1. Provide a concise executive overview (2-3 sentences).
        2. Extract the key highlights, skills, or achievements into bullet points.
        3. Keep the summary strictly factual based only on the provided context.
    """
    

    return client.chat.completions.create(
        model=settings.OPENAI_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
    )


def agent1(user_prompt: str):
    return client.chat.completions.create(
        model=settings.OPENAI_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are an assistant that matches the job description and resume skills and provides a percentage match.",
            },
            {"role": "user", "content": user_prompt},
        ],
    )