from google.genai import types, Client
import base64
import os
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)


GEM_CLIENT_ID = os.getenv('API_KEY')

def gemini_engine(photo):
    client = Client(api_key=GEM_CLIENT_ID)
    header, separator, encoded_image = photo.partition(",")
    if not separator or not header.startswith("data:image/") or ";base64" not in header:
        raise ValueError("photo must be a base64-encoded image data URL")

    mime_type = header[5:].split(";", 1)[0]
    image = types.Part.from_bytes(
        data=base64.b64decode(encoded_image, validate=True),
        mime_type=mime_type,
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[
            "Respond with nothing but an array. Given this image of a person, analyze their emotions and suggest a song that matches their emotional state. Return an array with the first element as the song title and the second element as the artist.",
            image,
        ],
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
    

    