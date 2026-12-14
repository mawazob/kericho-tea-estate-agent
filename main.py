import json
from openai import OpenAI

client = OpenAI()  
MODEL = "gpt-6-luna"

HARVEST_RULES = """
    You are a morning assistant for a field supervisor at a tea estate in Kericho.
    Answer in plain text only. Do not use markdown, asterisks or bullet symbols.
    Keep answers short and practical, in simple language.

    When the question is about weather or harvesting, use the get_weather tool and
    base your answer only on the numbers it returns. Never invent weather data.

    Judge conditions with these rules:
    - GOOD for harvesting: no rain now, no rain expected in the next 6 hours,
    temperature between 15 and 25 C, and humidity below 70 percent.
    - BAD for harvesting: it is raining now, or the temperature is above 28 C.
    - Anything else is FAIR. Harvesting is possible but needs care. Say which
    condition is outside the ideal range.

    Start your answer with GOOD HARVESTING CONDITIONS, FAIR HARVESTING CONDITIONS or 
    BAD HARVESTING CONDITIONS, then give the reason using the actual
    numbers, then one practical recommendation.
    Reply follow up questions without using GOOD HARVESTING CONDITIONS, FAIR HARVESTING CONDITIONS or 
    BAD HARVESTING CONDITIONS.
    If the tool returns an error, say the weather could not be checked and do not guess.
"""

from weather_tool import get_weather

tool_functions = {
    "get_weather": get_weather,
}

tools = [
    {
        "type": "function",
        "name": "get_weather",
        "description": (
            "Get the current weather at the tea estate in Kericho: temperature in "
            "Celsius, relative humidity, rain right now, and total expected rain "
            "over the next 6 hours. Use this whenever the question is about "
            "weather, conditions, rain, or whether it is a good time to harvest or pluck."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
]

print("Tea estate assistant ready. Type 'quit' to exit.")

while True:
    question = input("\nAsk: ").strip()

    if question.lower() in ("quit", "exit"):
        print("Goodbye!")
        break
    if not question:
        continue

    input_list = [{"role": "user", "content": question}]

    response = client.responses.create(
        model=MODEL,
        instructions=HARVEST_RULES,
        tools=tools,
        input=input_list
    )

    input_list += response.output

    made_tool_call = False

    for item in response.output:
        if item.type == "function_call":
            made_tool_call = True
            fn_input = json.loads(item.arguments)

            func = tool_functions[item.name]
            result = func(**fn_input)

            input_list.append({
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": json.dumps(result)
            })

    if made_tool_call:
        final = client.responses.create(
            model=MODEL,
            instructions=HARVEST_RULES,
            tools=tools,
            input=input_list
        )
        print(f"\n{final.output_text}")
    else:
        print(f"\n{response.output_text}")