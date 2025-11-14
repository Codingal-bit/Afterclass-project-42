import os
from google import genai
from google.genai import types
from colorama import init, Fore, Style
GEMINI_API_KEY = "AIzaSyDqy2dzInNKtLIccEC_UO1ctUbojlmZE6Y"
init(autoreset=True)
client = genai.Client(api_key=GEMINI_API_KEY)

def generate_response(prompt, temperature=0.3):
    try:
        contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(
            model="gemini-2.0-flash", contents=contents, config=config_params)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
def get_essay_details():
    topic = input(Fore.YELLOW + "What is the topic of your essay? ")
    essay_type = input(Fore.YELLOW + "What type of essay are you writing? (e.g., Argumentive, Expository, Descriptive, Persuasive, Analytical) ")
    print(Fore.GREEN + "\n Select the desired essay word count:")
    print(Fore.GREEN + "1. 300 words")
    print(Fore.GREEN + "2. 900 words")
    print(Fore.GREEN + "3. 1200 words")
    print(Fore.GREEN + "4. 2000 words")
    word_count_choice = input(Fore.YELLOW + "Please enter the number corresponding to your choice: ")
    word_count_dict = {"1": "300", "2": "900", "3": "1200", "4": "2000"}
    length = word_count_dict.get(word_count_choice, "300")
    target_audience = input(Fore.YELLOW + "What is your target audience for the essay? (e.g., High school students, professors)")
    specific_points = input("Do you have any specific points that must be included in the essay? ")
    stance = input(Fore.YELLOW + "What is your stance on the topic? (e.g., For, Against, Neutral) ")
    references = input(Fore.YELLOW + "Are there any sources, qutes, or references you'd like to include? ")
    writing_style = input(Fore.YELLOW + "Do you have any preferences for writing style? (e.g., Formal, converstional, Academic, Creative) ")
    outline_needed = input(Fore.YELLOW + "Whould you like the AI to suggest an outline first> (Yes/No) ").lower()
    return{
        "topic": topic,
        "essay_type" : essay_type,
        "length": length,
        "target_audience": target_audience,
        "specific_points": specific_points,
        "stance": stance,
        "references": references,
        "writing_style": writing_style,
        "outline_needed": outline_needed
    }
def generate_essay_content(details):
    temperature = float(input("Do you prefer a more creative and open-ended response (higher temp, e.g., 0.7) or a structurede response (lower temp, e.g., 0.2)? Enter temperature value: "))