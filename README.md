## Kericho Tea Estate Harvest Assistant

A command-line assistant for field supervisors at a tea estate in Kericho, Kenya. The supervisor types a question such as "Is today good for harvesting?" and gets a short, plain-language recommendation based on the current weather.

### How it works

1. You type a question.
2. The OpenAI model decides if it needs weather data.
3. If so, it asks the program to run the `get_weather` tool, which fetches current conditions and the next 6 hours of rain from Open-Meteo.
4. The model reads the result and replies with GOOD, FAIR or BAD, the reason, and one practical recommendation.

This project uses function calling: the model never fetches the weather itself, it only asks for the tool to be run.

### Setup

```
pip install -r requirements.txt
```

Set your OpenAI API key as an environment variable (never put it in the code).

Windows (PowerShell):

```
$env:OPENAI_API_KEY="your-key-here"
```

macOS / Linux:

```
export OPENAI_API_KEY="your-key-here"
```

### Run

```
python main.py
```

Type a question at the `Ask:` prompt. Type `quit` to exit.

### Harvest rules

- **GOOD:** no rain now or in the next 6 hours, 15-25 °C, humidity below 70%
- **BAD:** raining now, or above 28 °C
- **FAIR:** anything in between

The rules are in `HARVEST_RULES` in `main.py`. The 70% humidity limit is a placeholder and can be changed.

### Files

- `main.py`: question loop, tool definition, calls to the model
- `weather_tool.py`: fetches weather from Open-Meteo
- `requirements.txt`: Python libraries needed

### Limitations

- Fixed location (set in `weather_tool.py`) and forecast-model data, not field measurements.
- Needs an internet connection. If the weather can't be fetched, the assistant says so instead of guessing.
- Open-Meteo's free service is for non-commercial use.
- Advice only. The supervisor makes the final call.

## By

***Brian Mawazo***