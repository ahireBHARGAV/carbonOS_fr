import google.generativeai as genai

genai.configure(api_key="AIzaSyD3b5t-wWcVn0xdXnmV6Xv1-9DkcJY8et0")

print("--- Available Models ---")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(f"Name: {m.name}")