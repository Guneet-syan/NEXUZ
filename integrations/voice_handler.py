import os
import requests
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

class NexuzVoiceIntegrator:
    def __init__(self):
        self.twilio_client = Client(
            os.getenv("TWILIO_ACCOUNT_SID"), 
            os.getenv("TWILIO_AUTH_TOKEN")
        )
        self.elevenlabs_key = os.getenv("ELEVENLABS_API_KEY")
        self.voice_id = os.getenv("ELEVENLABS_VOICE_ID")

    def generate_speech_url(self, text):
        """Generates a speech audio file using ElevenLabs and returns a public URL or local path."""
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{self.voice_id}"
        headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": self.elevenlabs_key
        }
        data = {
            "text": text,
            "model_id": "eleven_monolingual_v1",
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.5
            }
        }
        
        # In a real implementation, you would upload this audio to S3/Cloudinary 
        # to get a public URL that Twilio can access via TwiML.
        # response = requests.post(url, json=data)
        # return "https://your-public-storage.com/voice-output.mp3"
        return "https://api.elevenlabs.io/v1/text-to-speech/..." # Mock URL

    def initiate_ai_call(self, to_number, script_text):
        """Initiates a Twilio call with AI-generated voice."""
        audio_url = self.generate_speech_url(script_text)
        
        twiml = f'<Response><Play>{audio_url}</Play></Response>'
        
        call = self.twilio_client.calls.create(
            twiml=twiml,
            to=to_number,
            from_=os.getenv("TWILIO_PHONE_NUMBER")
        )
        
        return {
            "call_sid": call.sid,
            "status": "initiated",
            "to": to_number
        }

if __name__ == "__main__":
    # Example usage
    # integrator = NexuzVoiceIntegrator()
    # result = integrator.initiate_ai_call("+1234567890", "Hello, this is NEXUZ AI. We are calling from the robotics department.")
    # print(result)
    print("Voice Integrator Ready.")
