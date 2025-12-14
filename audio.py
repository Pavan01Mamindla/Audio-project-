from gtts import gTTS
from playsound3 import playsound
audio="speech.mp3"
language='en'
sp=gTTS(text="iam doing now python practice," \
)
sp.save(audio)
playsound(audio)
print("===audio is playing===")

