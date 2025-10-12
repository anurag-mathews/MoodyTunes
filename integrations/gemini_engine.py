from google import genai
from google.genai import types
import ast
import os
from dotenv import load_dotenv
load_dotenv()

GEM_CLIENT_ID = os.getenv('API_KEY')

def gemini_engine(photo):
    client = genai.Client(api_key=GEM_CLIENT_ID)

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite", 
        config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_budget=0),
        temperature=1.2
    ),
        contents=["Respond to the following with nothing but an array. Given the following base64 image of a person, analyze them for emotions and suggest a song that matches their emotional state. Specificly, give me an array with the first element as a string representing the song title and the second element as a string representing the song artist.", photo]
        ).text
    
    print(type(response))
    print(response)
    index1 = response.index('"')+1
    index2 = response.index('"', index1+1)
    index3 = response.index('"', index2+1)+1
    index4 = response.index('"', index3+1)
    song = [response[index1:index2], response[index3:index4]]
    print(song)
    return song
    

    