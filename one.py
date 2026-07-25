import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client=Groq()

def run_one_shot():
    print("---one shot prompting---")
    prompt="""
    Convert sentences into a polite professional tone.

    Example:
    Input:Send me the file now.
    Output:Could you please send me the file when you get a chance?

    Input:Fix this issue today.
    Output:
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
    run_one_shot()