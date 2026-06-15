from gtts import gTTS

tts = gTTS("Hello World", lang="en")
tts.save("test.mp3")

print("Success!")