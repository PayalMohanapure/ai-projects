import asyncio
from dotenv import load_dotenv
import speech_recognition as sr
from openai import OpenAI, AsyncOpenAI
from openai.helpers import LocalAudioPlayer

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
async_client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are a smart, friendly voice assistant.
Reply in short, natural spoken sentences.
"""

async def tts(speech: str):
    async with async_client.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",
        voice="coral",
        input=speech,
        response_format="pcm",
    ) as response:
        await LocalAudioPlayer().play(response)


def main():
    r = sr.Recognizer()

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)

        while True:
            print("\n🎤 Speak something...")
            audio = r.listen(source)

            try:
                print("🧠 Converting speech to text...")
                stt = r.recognize_google(audio)
                print("You said:", stt)

            except sr.UnknownValueError:
                print("❌ Could not understand.")
                continue
            except sr.RequestError as e:
                print(f"❌ Speech recognition error: {e}")
                continue

            messages.append({"role": "user", "content": stt})

            print("🤖 Thinking...")
            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=messages
            )

            reply = response.choices[0].message.content
            print("AI says:", reply)

            messages.append({"role": "assistant", "content": reply})

            asyncio.run(tts(reply))


if __name__ == "__main__":
    main()
