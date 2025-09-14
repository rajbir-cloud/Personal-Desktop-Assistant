import os
import webbrowser

def music():
    name = input("Enter name to paly as music: ")
    
    webbrowser.open(f"https://www.youtube.com/results?search_query={name}")
    
music()