import google.generativeai as genai
from django.conf import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

model = genai.GenerativeModel("models/gemini-1.5-flash")

response = model.generate_content("Generate one simple MCQ on Ohm's Law")
print(response.text)
