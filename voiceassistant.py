import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import wikipedia
import os


engine = pyttsx3.init("sapi5")
voices = engine.getProperty('voices')
#print(voices[1].id)
engine.setProperty('voice', voices[1].id)

def speak(audio): 
  engine.say(audio)
  engine.runAndWait()

def wishMe():
 hour = int(datetime.datetime.now().hour)
 if hour>0 and hour<12:
   speak("Good Morning!")

 elif hour>=12 and hour<18:
  speak("Good Afternoon!")

 else:
  speak("Good Evening!")
  speak("I am vira . Please tell me how may I help you")

def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threahold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print("User said:{query}\n")
    except Exception:
       #print(e)
       print("Say that again please...")
       return "None"
    return query 

  
if __name__=="__main__":
    wishMe()
    while True:
       query = takecommand().lower()

       if 'wikipedia' in query:
           speak('Searching wikipedia...')
           query = query.replace("wikipedia","")
           results = wikipedia.summary(query, sentences=2)
           speak("According to wikipedia")
           print(results)
           speak(results)

       elif 'open youtube' in query:
          webbrowser.open("https://youtube.com")

       elif 'open google' in query:
          webbrowser.open("https://google.com")

 
       elif 'the time' in query:
           strTime = datetime.datetime.now().strftime("%H:%M:%S")
           speak(f"Mam,the time is {strTime}")

       elif 'open code' in query :
          codepath = "C:\\Users\\naren\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
          os.startfile(codepath)