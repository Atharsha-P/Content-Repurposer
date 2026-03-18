import google.generativeai as genai

genai.configure(api_key="AIzaSyC-fKWeIcbuJWyS6zUJtKhocdaeKWANv3U")

model = genai.GenerativeModel("gemini-2.5-flash")

response = model.generate_content("Explain AI in simple terms")

print(response.text)