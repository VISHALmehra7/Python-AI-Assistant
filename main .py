import speech_recognition as sr
import webbrowser as wb
import pyttsx3
from gtts import gTTS
import pygame
import os
import musicLibrary
import requests
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


recogniser = sr.Recognizer()
engine = pyttsx3.init("sapi5")

def speak(text):     # speak function so that gtts will say what ever you give the text
   
    # engine.say(text)
    # engine.runAndWait()
    
   tts =  gTTS(text ,lang='en')
   tts.save("temp.mp3")
   pygame.mixer.init()     # pygame is used so that gtts can speak using mp3 file
   pygame.mixer.music.load("temp.mp3")
   pygame.mixer.music.play()

   while pygame.mixer.music.get_busy():
     pygame.time.Clock().tick(10)
    
   pygame.mixer.music.unload()
   os.remove("temp.mp3")


def process_command(c):
  if("open google" in c.lower()):
    wb.open("https://www.google.com")
  elif("open linkedin" in c.lower()):
    wb.open("https://www.linkedin.com")
  elif("open naukri" in c.lower()):
    wb.open("https://www.naukri.com")
  elif("play skyfall" in c.lower()):
    wb.open(musicLibrary.music_dict["skyfall"])
  elif("play astronaut" in c.lower()):
    wb.open(musicLibrary.music_dict["astronaut"])
  elif("play wolf" in c.lower()):
    wb.open(musicLibrary.music_dict["wolf"])
  elif("play senorita" in c.lower()):
    wb.open(musicLibrary.music_dict["senorita"])
  elif("read news" in c.lower()):
    read_news()
  else:
   result = ai_process(c)
   speak(result)

  

# Fetching news api using requests module

news_api_key=os.getenv("NEWS_API_KEY")

url = f"https://newsapi.org/v2/everything?domains=wsj.com&apiKey={news_api_key}"

response = requests.get(url)
 
data = response.json()
articles = data.get("articles",[])
all_news_titles = []

for article in articles:
  all_news_titles.append(article["title"])


def read_news():
  for title in all_news_titles:
    speak(title)



# giving command to openai and returning the response to the gtts
open_ai_api_key =os.getenv("OPEN_AI_API_KEY")


def ai_process(command):
  client = OpenAI(
    api_key=open_ai_api_key

)

  response = client.responses.create(
      model="gpt-5",
      input=[
          {"role": "system", "content": "You are a helpful assistant named friday skilled in general task like Alexa and Google Cloud"},
        {"role": "user", "content": command}
      ]
  )

  return response.output_text


if __name__ == "__main__":
  speak("Initializing Friday...")
  while True:
      try:
       with sr.Microphone() as source :
        print("Listening...")
        audio_text = recogniser.listen(source,timeout=5,phrase_time_limit=5)
       print("Recognising...")
       word = recogniser.recognize_google(audio_text)
       if(word.lower() == "friday"):
         speak("yes")
         with sr.Microphone() as source:
           print("Jarvis Activated")
           audio = recogniser.listen(source)
           command = recogniser.recognize_google(audio)
           process_command(command)
      except Exception as e:
        speak("Sorry i did not catch that")
        print(e) 
