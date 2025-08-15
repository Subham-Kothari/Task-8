import webbrowser
import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os 
import random

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
# print(voices[1].id)
engine.setProperty("voice", voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishme():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning!")

    elif hour >= 12 and hour < 18:
        speak("Good Afternoon!")

    else:
        speak("Good Evening!")

    speak("I am Jarvis Sir, Please tell me how may I help you!")

def takecommand():
    '''It Takes microphone input from the user and returns output'''
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing!")
        query = r.recognize_google(audio, language = 'en-in')
        print(f"User Said: {query}\n")

    except Exception as e:
        print(e)
        print("Say That Again Please...")
        return "None"
    return query

# def sendEmail(to, content):
#     server = smtplib.SMTP("smtp.gmail.com", 587)
#     server.ehlo()
#     server.starttls()
#     server.login("yourEmail@gmail.com", "your-password")
#     server.sendmail("yourEmail@gmail.com", to, content)
#     server.close()

if __name__ == "__main__":
    wishme()
    while True:
        query = takecommand().lower()
        # Logic for execurting tasks based on Query
        if "wikipedia" in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According To the Wikipedia")
            print(results)
            speak(results)

        elif "open youtube" in query:
            webbrowser.open("youtube.com")

        elif "open google" in query:
            webbrowser.open("google.com")

        elif "open stack overflow" in query:
            webbrowser.open("stackoverflow.com")

        elif "play music" in query:
            music_dir = "C:\\Users\\91962\\song"
            songs = os.listdir(music_dir)                            # Returns a List
            ran = random.randint(0, len(songs)-1)
            os.startfile(songs[ran])

        elif "the time" in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            print(strTime)
            speak(f"Sir,the time is {strTime}")

        elif "open code" in query:
            codePath = "C:\\Users\\91962\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            speak("opening code, sir")
            os.startfile(codePath)

        # elif "email to shubham" in query:
        #     try:
        #         speak("What should I say?")
        #         content = takecommand()
        #         to = "shubhamyourEmail@gmail.com"
        #         sendEmail(to, content)
        #         speak("Email has been sent!")

        #     except Exception as e:
        #         print(e)
        #         speak("Sorry Boss Shubham, I am unable to send the email")

        elif "open my to do list" in query:
            with open("To Do List.txt", "a") as f:
                speak("What do you want to add in your to do list, Boss?")
                item = takecommand()
                f.write(f"\n{item}")
                speak("Your To Do List has been updated Boss!")
                print("Your To Do List has been updated Boss!")

        elif "stop" == query:
            exit()
            

