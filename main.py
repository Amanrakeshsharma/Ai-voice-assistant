import speech_recognition as sr
import webbrowser
import pyttsx3 
import musicLibrary
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
      if "open google" in c.lower():
       webbrowser.open("https://google.com")

      elif "open youtube" in c.lower():
       webbrowser.open("https://youtube.com")

      elif "open instagram" in c.lower():
       webbrowser.open("https://instagram.com")

      elif "open github" in c.lower():
       webbrowser.open("https://github.com")

      elif "open youtube" in c.lower():
       webbrowser.open("https://youtube.com")

      elif "open youtube" in c.lower():
       webbrowser.open("https://youtube.com")
      elif "open linkedin" in c.lower():
       webbrowser.open("https://linkedin.com")
      
      elif c.lower().startswith("play"):
         song=c.lower().split(" ")[1]
         link=musicLibrary.music[song]
         webbrowser.open(link)

   
if __name__ == "__main__":
    speak("Intializing butler...")
    while True:
        r=sr.Recognizer()
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio=r.listen(source,timeout=5,phrase_time_limit=5)
            word =r.recognize_google(audio)
            if "butler" in word.lower():
                speak("how may i help you...")
                with sr.Microphone() as source:
                    print("Butler Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
 
                    processCommand(command)

        except Exception  as e:
          print("Error; {0}".format(e))