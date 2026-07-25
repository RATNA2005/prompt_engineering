import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client=Groq()

def run_role_prompting():
    print("---Role prompting and System prompting---")
    system_prompt="You are a helpful python teacher.Explain concepts clearly, use beginner-friendly examples"
    user_prompt="explain decorators in Python"
    print(f"System prompt:\n{system_prompt}\n")
    print(f"User prompt:\n{user_prompt}\n")


    response=client.chat.completions.create(
        messages=[
            {
                "role":"system",
                "content":system_prompt,
            },
            {
                "role":"user",
                "content":user_prompt,
            }
        ],
        model="llama-3.1-8b-instant",
    )
    print(f"Response:\n{response.choices[0].message.content}\n")

if __name__=="__main__":
    run_role_prompting()