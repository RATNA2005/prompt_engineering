import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client=Groq()

def run_zero_shot():
    print("---zero shot prompting---")
    prompt="""
    Translate the following English sentences into Hindi:
    I am learning Python with AI
    """

    print(f"prompt:\n{prompt}\n")

    response=client.chat.completions.create(
        messages=[
            {
                "role":"user",
                "content":prompt,
            }
        ],
        model="llama-3.1-8b-instant",
    )
    print(f"Response:\n{response.choices[0].message.content}\n")

if __name__=="__main__":
    run_zero_shot()