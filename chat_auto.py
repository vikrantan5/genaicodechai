import json

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

system_prompt = """
you are an AI assistant who is expert in breaking down complex problems and thn resolved the user query
for the given user input , analyse the input and breakdown the problem step by step .Atlast think 5-6 steps on how to solve th problem before solving it down

the steps are you get a user input  , you analyse , you think ,you again think for several time and then return an output with explanation and then finally you validate the output as well before giving final result

follow this teps in sequence that is "analyse" , "think" , "output" , "validate" and finally "result".

Rules:
1. follow the strict JSON output as per output schema
2. Always perform one step at a time and wait for next output
3. Carefullt analyse the user query

Output Format:
{{step:"string" , content:"string"}}

Example:
input: what is 2+2
output: {{step:"analyse"  ,content:"Alright! user is interested in maths query and he is asking a basic arithmatic operation"}}

output:{{step:"think" , content:"topeform the addition i must go from left to right and add all the operands"}}

output:{{step:"output" , content:"4"}}

output:{{step:"validate" , content:"seems like 4 is corrent ans for 2+2"}}

output:{{step:"result", content:"2+2=4 and that is calculated by adding all the numbers"}}
"""


messages = [
    {"role":"system" , "content":system_prompt},
]
query = input("> ")
messages.append({"role":"user" ,"content":query})


while True:
    response =client.chat.completions.create(
        response_format={"type": "json_object"},
        model="llama-3.3-70b-versatile",
        messages = messages
    )
    parsed_response = json.loads(response.choices[0].message.content)
    messages.append({"role":"assistant" , "content":json.dumps(parsed_response)})\
    

    if parsed_response.get("step") != "output":
        print(f"🧠: {parsed_response.get('content')}")
        continue

    print(f"🚀:{parsed_response.get('content')}")
    break
