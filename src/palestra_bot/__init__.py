import os 
import json
from datetime import datetime
from openai import OpenAI
import chainlit as cl 
from dotenv import load_dotenv
from tools import GymCourseTool, GymScheduleTool, TrainerBookingTool  

load_dotenv()

OPENAI_KEY = os.getenv('OPENAI_API_KEY')
client = OpenAI(api_key=OPENAI_KEY)

# Inizializzazione delle classi/strumenti della palestra
course_tool = GymCourseTool()
schedule_tool = GymScheduleTool()
booking_tool = TrainerBookingTool()

# Modifica delle definizioni delle funzioni (Function Calling)
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_course_info",
            "description": "Ottiene informazioni sui dettagli di un corso specifico della palestra (es: intensità, descrizione, durata)",
            "parameters": {
                "type": "object",
                "properties": {
                    "course_name": {
                        "type": "string",
                        "description": "Nome del corso della palestra (es. Crossfit, Pilates, Spinning, Yoga)"
                    }
                },
                "required": ["course_name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_gym_classes",
            "description": "Ottiene il calendario delle lezioni imminenti in palestra o filtra per corso specifico",
            "parameters": {
                "type": "object",
                "properties": {
                    "course_name": {
                        "type": "string",
                        "description": "Nome del corso specifico (opzionale)"
                    },
                    "start_date": {
                        "type": "string",
                        "description": "Data di partenza per controllare le lezioni (formato YYYY-MM-DD)"
                    }
                }
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "book_pt_session",
            "description": "Prenota una sessione di consulenza privata o scheda di allenamento con un Personal Trainer",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {
                        "type": "string",
                        "description": "Data dell'appuntamento (formato YYYY-MM-DD)"
                    },
                    "time": {
                        "type": "string",
                        "description": "Orario richiesto (formato HH:MM)"
                    },
                    "trainer_id": {
                        "type": "string",
                        "description": "Codice ID del trainer (opzionale, es: PT01)"
                    }
                },
                "required": ["date", "time"]
            }
        }
    }
]

def handle_tool_call(tool_call) -> str:
    function_args = json.loads(tool_call.function.arguments)

    print(f"\n[CALLING TOOL]: {tool_call.function.name} with args {function_args}")

    if tool_call.function.name == "get_course_info":
        return course_tool.get_info(**function_args)
    elif tool_call.function.name == "get_gym_classes":
        return schedule_tool.get_classes(**function_args)
    elif tool_call.function.name == "book_pt_session":
        return booking_tool.book_session(**function_args)

    return "Strumento non riconosciuto."

def llm(messages):
    return client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=TOOLS,
        tool_choice="auto"
    )

@cl.on_chat_start
def on_chat_start():
    today = datetime.today().strftime("%Y-%m-%d")
    # Modificato il system message per indicare il focus sul fitness e sui trainer
    cl.user_session.set("messages", [ 
        {
            "role": "developer", 
            "content": f"Sei un assistente virtuale cordiale ed efficiente per la palestra 'Olimpo Fitness'. Aiuti gli utenti a scoprire i dettagli dei corsi, consultare gli orari delle lezioni e prenotare sessioni private con i personal trainer (docenti). Oggi e' il {today}."
        }
    ])

@cl.on_message
async def main(message: cl.Message):
    user_message = message.content
    messages = cl.user_session.get("messages")
    messages.append({"role": "user", "content": user_message})

    while True:
        completion = llm(messages)
        response_message = completion.choices[0].message
        tool_calls = response_message.tool_calls

        if response_message.refusal:
            break
        
        if response_message.content:
            messages.append(response_message)
            break    
        
        if tool_calls:
            messages.append(response_message)
            for tool_call in tool_calls:
                function_response = handle_tool_call(tool_call)
                messages.append({
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": tool_call.function.name,
                    "content": function_response,
                })

    cl.user_session.set("messages", messages)
    
    await cl.Message(
        author="assistant",
        content=messages[-1].content
    ).send()