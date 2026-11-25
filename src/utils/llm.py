from openai import OpenAI
from src.utils.settings import settings
import requests
client = OpenAI(api_key=settings.OPENAI_API_KEY)

def agent(user_prompt: str):

    response = requests.get("http://127.0.0.1:8081/prompt/get-prompt/18b348ff-0879-47b8-b60a-30d4f2983c7d")
    if not response.status_code == 200:
        raise Exception(f"Failed to fetch prompt: {response.status_code} - {response.text}")
    
    print("-----------**LOG: PROMPT-RETRIEVED**------------", end="\n\n")
    print(response.json())
    print("------------------------------------------------", end="\n\n")

    SYSTEM_PROMPT = response.json().get("prompt")

    agent_response = client.chat.completions.create(
        model=settings.OPENAI_MODEL,
        messages=[
            
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": user_prompt
                }  
        ],
    )
   
    return agent_response

def agent1(user_prompt: str):
    agent_response = client.chat.completions.create(
        model=settings.OPENAI_MODEL,
        messages=[
            
                {
                    "role": "assistant",
                    "content": "You are an assisstant and you just match the job description and resume skills and also provide percentage match"
                },
                {
                    "role": "user",
                    "content": user_prompt
                }  
        ],
    )
   
    return agent_response

