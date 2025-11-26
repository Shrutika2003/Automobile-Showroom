# import google.generativeai as genai

# genai.configure(api_key="AIzaSyDcf7R3zLUiib1jtPdCYl6IipTgH1fJynY")
# model = genai.GenerativeModel("gemini-pro")

# prompt=input('Enter-prompt: ')

# response = model.generate_content(prompt)
# print(response.text)





import google.generativeai as genai

# Configure API key (replace with your actual key)
genai.configure(api_key="AIzaSyDpwzJXEQytDyukb-CwcMau5r6sAc-3n-E")

# Use latest Gemini model
model = genai.GenerativeModel("gemini-2.0-flash")

prompt = input("Enter-prompt: ")

# Generate response
response = model.generate_content(prompt)

# Print result
print(response.text)




# import google.generativeai as genai

# genai.configure(api_key="AIzaSyDpwzJXEQytDyukb-CwcMau5r6sAc-3n-E")

# for m in genai.list_models():
#     print(m.name)
