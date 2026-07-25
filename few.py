import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client=Groq()

def run_few_shot():
    print("---few shot prompting---")
    prompt="""
    Classify customer feedback as Positive, Negative, or Neutral

    Example1:
    Feedback:The app is very easy to use.
    Sentiment:Positive
    
    Example2:
    Feedback:The app creates every time I open it.
    Sentiment:Negative

    Example3:
    Feedback:The app has a blue login screen.
    Sentiment:Neutral

    Now classigy this:
    Feedback:The new update made the app much faster.
    Sentiment:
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
    run_few_shot()