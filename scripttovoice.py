# Install library first:
# pip install gTTS playsound

from gtts import gTTS
import playsound

def read_script(script_text):
    tts = gTTS(text=script_text, lang='en')
    tts.save("script.mp3")
    playsound.playsound("script.mp3")

# Example
script = "Welcome to today's story. Once upon a time, in a faraway land..."
read_script(script)
