import speech_recognition
import datetime
import pyttsx3
import os
import wikipedia
import sys
import webbrowser
import requests
import pywhatkit as kit
import shutil
import pyautogui
from pynput.keyboard import Key,Controller
from time import sleep
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib
import getpass
import speedtest



engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
rate = engine.setProperty("rate",170)

def speak(audio):
    engine.say(audio)
    print(audio)
    engine.runAndWait()

def takeCommand():
    r = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as source:
        print("Listening.....")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source,0,4)

    try:
        print("Understanding..")
        query  = r.recognize_google(audio,language='en-in')
        print(f"You Said: {query}\n")
    except Exception as e:
        print("Say that again")
        return "None"
    return query
        
keyboard = Controller()
def volumeup():
    for i in range(5):
        keyboard.press(Key.media_volume_up)
        keyboard.release(Key.media_volume_up)
        sleep(0.1)
        
def volumedown():
    for i in range(5):
        keyboard.press(Key.media_volume_down)
        keyboard.release(Key.media_volume_down)
        sleep(0.1)

#---------------------- File operations----------------------
def find_files(filename):
    """Search for files matching the filename pattern"""
    matches = []
    for root, _, files in os.walk('/'):
        for file in files:
            if filename.lower() in file.lower():
                full_path = os.path.join(root, file)
                matches.append(full_path)
    return matches

def rename_file(old_path, new_name):
    """Rename a file with confirmation"""
    directory = os.path.dirname(old_path)
    new_path = os.path.join(directory, new_name)
    
    if not os.path.exists(new_path):
        os.rename(old_path, new_path)
        speak(f"File renamed to {new_name}")
    else:
        speak("A file with that name already exists.")

def delete_file(file_path):
    """Delete a file with confirmation"""
    speak(f"Are you sure you want to delete {os.path.basename(file_path)}?")
    confirmation = takeCommand()
    
    if confirmation and ('yes' in confirmation or 'confirm' in confirmation):
        os.remove(file_path)
        speak("File deleted successfully")
    else:
        speak("Deletion cancelled")

def lock_screen():
    """Lock the screen"""
    speak("Locking screen")
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.user32.LockWorkStation()

def restart_system():
    """Restart the computer"""
    speak("Restarting system now")
    if sys.platform == "win32":
        os.system("shutdown /r /t 0")

def file_command():
    while True:
        command = takeCommand().lower()
        
        if command is None:
            continue
            
        if "search file" in command:
            speak("What is the filename?")
            filename = takeCommand().lower()
            
            if filename:
                results = find_files(filename)
                
                if results:
                    speak(f"Found {len(results)} files:")
                    for i, path in enumerate(results[:5]):  # Limit to first 5 results
                        speak(f"{i+1}. {path}")
                    
                    if len(results) > 5:
                        speak(f"...and {len(results)-5} more files")
                        
                    speak("Would you like to perform actions on these files? Say rename or delete.")
                else:
                    speak("No files found")
                    
        elif "rename" in command:
            speak("Which file number would you like to rename?")
            num = takeCommand()
            
            try:
                index = int(num) - 1
                old_path = results[index]
                speak("What should the new name be?")
                new_name = takeCommand().lower()
                
                if new_name:
                    rename_file(old_path, new_name)
            except (IndexError, ValueError):
                speak("Invalid selection")
                
        elif "delete" in command:
            speak("Which file number would you like to delete?")
            num = takeCommand().lower
            
            try:
                index = int(num) - 1
                delete_file(results[index])
            except (IndexError, ValueError):
                speak("Invalid selection")
                
        elif "exit" in command or "quit" in command:
            speak("Goodbye!")
            break

# function that send email 
def send_email():
    # Get user input
    sender_email = input("Enter your email address: ")
    password = getpass.getpass("Enter your email password: ")
    recipient_email = input("Enter recipient's email address: ")
    subject = input("Enter email subject: ")
    body = input("Enter email body (press Enter twice to finish):\n")
    
    # Handle multi-line body input
    while True:
        line = input()
        if line == "":
            break
        body += line + "\n"

    # Create email message
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = subject
    message.attach(MIMEText(body, "plain"))

    try:
        # Set up SMTP server (using Gmail as example)
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, password)
        
        # Send email
        server.send_message(message)
        print("Email sent successfully!")
        
    except Exception as e:
        print(f"Error: {e}")
        print("Failed to send email. Please check your credentials and network connection.")
        
    finally:
        server.quit()

def alarm(query):
    timehere = open("Alarmtext.txt","a")
    timehere.write(query)
    timehere.close()
    os.startfile("alarm.py")

def search_on_wikipedia(query):
    try:
        if "wikipedia" in query:
            query = query.replace("wikipedia", "")
            
        wikipedia.set_lang("en")
        
        results = wikipedia.summary(query, sentences=2)
        return results
    
    except wikipedia.exceptions.DisambiguationError as e:
        return "There are multiple results. please be more spcecific."
    except wikipedia.exceptions.PageError as e:
        return "sorry, i couldn't find any reults in wikipedia."
    except Exception as e:
        return "Sorry, I encountered an error."
        
def youtube(video_name):
    speak("verfiy the video name to search")
    kit.platonyt(video_name)

def greetMe():
    hour  = int(datetime.datetime.now().hour)
    if hour>=0 and hour<=12:
        speak("Good Morning,sir. Please tell me, How can I help you ?")
    elif hour >12 and hour<=18:
        speak("Good Afternoon,sir. Please tell me, How can I help you ?")
    else:
        speak("Good Evening,sir. Please tell me, How can I help you ?")

if __name__ == "__main__":
            greetMe()

            while True:
                query = takeCommand().lower()
                if "go to sleep" in query:
                    speak("Ok sir , You can me call anytime")
                    break 
                
                elif "hello" in query or "hi" in query:
                    speak("Hello sir, how are you ?")
                    
                elif "i am fine" in query:
                    speak("that's great, sir")
                    
                elif "how are you" in query:
                    speak("Perfect, sir")
                    
                elif "thankk you" in query:
                    speak("you are welcome, sir")
                
                elif "current time" in query:
                    strTime = datetime.datetime.now().strftime("%H:%M")    
                    speak(f"Sir, the time is {strTime}")
                
                elif "pause" in query:
                    pyautogui.press("k")
                    speak("video paused")
                    
                elif "play" in query:
                    pyautogui.press("k")
                    speak("video played")
                    
                elif "mute" in query:
                    pyautogui.press("m")
                    speak("video muted")

                elif "volume up" in query:
                    speak("Turning volume up,sir")
                    volumeup()
                    
                elif "volume down" in query:
                    speak("Turning volume down, sir")
                    volumedown()
                
                elif "set an alarm" in query:
                    print("input time example:- 10 and 10 and 10")
                    speak("Set the time")
                    a = input("Please tell the time :- ")
                    alarm(a)
                    speak("Done,sir")
                
                elif "screenshot" in query:
                    speak("taking screenshot...")
                    import pyautogui #pip install pyautogui
                    im = pyautogui.screenshot()
                    im.save("ss.jpg")
                
                elif "click my photo" in query:
                    pyautogui.press("super")
                    pyautogui.typewrite("camera")
                    pyautogui.press("enter")
                    pyautogui.sleep(2)
                    speak("SMILE")
                    pyautogui.press("enter")
                
                elif "youtube search" in query:
                        name = input("what you wan to search on youtube: ")
                        speak("Searching on youtube...")
                        webbrowser.open(f"https://www.youtube.com/results?search_query={name}")
                
                elif "search on google" in query or "google search" in query:
                    gname = input("What you would want to search on google:")
                    speak("searching on google...")
                    webbrowser.open(f"https://www.google.com/search?q={gname}")
                
                elif "internet speed" in query:
                    speak("finding the internet speed...")
                    wifi  = speedtest.Speedtest()
                    upload_net = wifi.upload()/1048576         #Megabyte = 1024*1024 Bytes
                    download_net = wifi.download()/1048576
                    print("Wifi Upload Speed is", upload_net)
                    print("Wifi download speed is ",download_net)
                    speak(f"Wifi download speed is {download_net}")
                    speak(f"Wifi Upload speed is {upload_net}")
                
                elif "open notepad" in query or "notepad" in query:
                    speak("opening notepad...")
                    path_of_notepad = r"C:\Windows\notepad.exe"
                    os.startfile(path_of_notepad)
            
                elif "open chrome" in query or "chrome" in query:
                    speak("opening chrome...")
                    path_of_chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
                    os.startfile(path_of_chrome)
                
                elif "open terminal" in query or "open command interface" in query or "terminal" in query:
                    speak("opening terminal sir....")
                    terminal_path = r"C:\Windows\System32\cmd.exe"
                    os.startfile(terminal_path)
                
                elif "open control panel" in query or "control panel open" in query or "control panel" in query:
                    speak("opening control panel")
                    controlpannel_path = r"C:\Users\admin\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\System Tools\Control Panel.lnk"
                    os.startfile(controlpannel_path)
                    
                elif "open microsoft edge" in query or "open microsoft browser" in query:
                    speak("opening MS Edge...")
                    ms_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
                    os.startfile(ms_path)
                
                elif "open youtube" in query or "youtube" in query:
                    speak("opening youtube...")
                    webbrowser.open("https://youtube.com")
                    
                elif "search wikipedia" in query or "wikipedia" in query:
                    result = search_on_wikipedia(query)
                    print(query)
                    speak(result)
                    
                elif "open facebook" in query or "facebook" in query:
                    speak("opening facebook...")
                    webbrowser.open("https://facebook.com")
                    
                elif "open github" in query or "code page" in query:
                    speak("opening github...")
                    webbrowser.open("https://github.com")
                    
                elif "open instagram" in query or "instagram" in query:
                    speak("opening instagram...")
                    webbrowser.open("https://instagram.com")
                    
                elif "open tiktok" in query or "tiktok" in query:
                    speak("opening tiktok")
                    webbrowser.open("https://tiktok.com")
                
                elif "open chatgpt" in query or "chatgpt" in query or "open ai" in query:
                    speak("opening chatgpt")
                    webbrowser.open("https://chatgpt.com")
                
                elif "open excel" in query or "excel" in query:
                    speak("opening excel...")
                    excel_path = r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Microsoft Office\Microsoft Office Excel 2007.lnk"
                    os.startfile(excel_path)        
                
                elif "open word" in query or "microsoft word" in query:
                    speak("opening word...")
                    word_path = r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Microsoft Office\Microsoft Office Word 2007.lnk"
                    os.startfile(word_path)
                
                elif "open vscode" in query or "code editor" in query:
                    speak("opening vscode...")
                    vs_path = r"C:\Users\admin\AppData\Local\Programs\Microsoft VS Code\Code.exe"
                    os.startfile(vs_path)
                
                elif "open powerpoint" in query or "power point" in query:
                    speak("opening power point...")
                    pp_path = r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Microsoft Office\Microsoft Office PowerPoint 2007.lnk"
                    os.startfile(pp_path)
                
                elif "file operations" in query or "file operation" in query:
                    file_command()
                
                elif "send email" in query or "email" in query:
                    speak("searching email sender...")
                    send_email()

                elif "shutdown the system" in query:
                    speak("Are You sure you want to shutdown")
                    shutdown = input("Do you wish to shutdown your computer? (yes/no)")
                    if shutdown == "yes":
                        os.system("shutdown /s /t 1")

                    elif shutdown == "no":
                        break
                
                elif "restart the system" in query or "restart" in query:
                    speak("restarting the system...")
                    restart_system()
                    
                elif "lock the system" in query or "system lock" in query:
                    speak("locking the system...")
                    lock_screen()
                    
                elif "whatsapp" in query:
                    from whatsapp import sendMessage
                    sendMessage()
                    
                elif "exit" in query or "sleep" in query :
                    speak("Going to sleep,sir")
                    exit()
                    
                
                
                