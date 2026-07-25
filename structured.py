import os
from dotenv import load_dotenv
import json
from groq import Groq

load_dotenv()
#it automatically pulls the API key from the .env file
client=Groq()

def run_json_output():
    print("---Structured Output:JSON ---")

    prompt="""
    Extract the name,email,and skill from the text below.
    Return only valid JSON.Do not include any introductory or explanatory text.
    
    Text:
    My name is Ratna. My email is ratna@example.com.I know Python.
    
    JSON format:
    {
      "name":"",
      "email":"",
      "skill":""
    }
    """

    print(f"Prompt:\n{prompt}\n")

    response = client.chat.completions.create(
        messages=[
            {
                "role":"user",
                "content":prompt,
            }
        ],
        model="llama-3.1-8b-instant",
        response_format={"type":"json_object"}
    )
    output = response.choices[0].message.content
    print(f"raw response:\n{output}\n")

    try:
        parsed_json = json.loads(output)
        print("successfully pardes json in python")
        print(json.dumps(parsed_json,indent=2))
        print(f"name extracted:{parsed_json.get('name')}")
    except Exception as e:
        print(f"Failed to parse JSON:{e}")

if __name__ == "__main__":
    run_json_output()