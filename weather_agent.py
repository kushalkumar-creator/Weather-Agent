from dotenv import load_dotenv
from google import genai
import json

load_dotenv()

client = genai.Client()

def get_weather(city):
    return "31 degree celcius"

system_prompt = """
    You are an helpful AI Assistant who is specialized in resolving user query.
    You work on start, plan, action, observe mode.
    For the given user query and available tools, plan the step by step execution, based on the planning,
    relevant tool from the available tool. and based on the tool selection you perform an action to call the tool.
    Wait for the observation and based on the observation from the tool call resolve the user query.

    Rules:
    - Follow the output JSON format.
    - Always perform one step and wait for next input
    - Carefully analyse the user query

    Output JSON Format:
    {{
        "step" : "string",
        "content" : "string",
        "function" : "The name of the function if the step is action",
        "input" : "The input parameter for the function",
    }}

    Available Tools:
    1. get_weather(city):
        Input: city name

    Example:
    User query: What is the weather of new york?
    Output: {{"step": "plan", "content": "The user is interested in the weather data of new york"}}
    Output: {{"step": "plan", "content": "From the available tool i should call get weather"}}
    Output: {{"step": "action", "function": "get_weather", "input": "new york"}}
    Output: {{"step": "observe", "output": "12 Degree Cel"}}
    Output: {{"step": "output", "content": "The weather for the new york seems to be 12 degrees."}}


"""

# query = input("> ")

messages = [
    {
        "role": "user",
        "parts": [{"text": "What is the current weather in Patiala"}]
    },
    {
        "role": "model",
        "parts": [{"text": json.dumps({
            "step": "plan",
            "content": "The user is asking for the current weather in Patiala."
    })}]
    },
    {
        "role": "user",
        "parts": [{"text": "Continue to the next step."}]
    },
    {
        "role": "model",
        "parts": [{"text": json.dumps({
            "step": "plan",
            "content": "From the available tools, I should call get_weather for Patiala.",
            "function": "get_weather", "input": "Patiala"
    })}]
    },
    {
        "role": "user",
        "parts": [{"text": "Continue to the next step."}]
    },
    {
        "role": "model",
        "parts": [{"text": json.dumps({
            "step": "observe",
            "content": "31 Degree Cel.",
    })}]
    },
    {
        "role": "user",
        "parts": [{"text": "Continue to the next step."}]
    },
    {
        "role": "model",
        "parts": [{"text": json.dumps({
            "step": "output",
            "content": "The current weather in Patiala is 31 degrees Celsius.",
    })}]
    },
    {
        "role": "user",
        "parts": [{"text": "Thank You"}]
    },
]

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=messages,
    config=genai.types.GenerateContentConfig(
        system_instruction=system_prompt,
        response_mime_type="application/json",
    )
)

print(response.text)