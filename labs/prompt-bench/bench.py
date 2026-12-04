import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

def ask(endpoint, prompt, schema=None):
    payload = {"model":"local","temperature":0,"seed":7,"max_tokens":20,"messages":[{"role":"user","content":prompt}]}
    if schema:
        payload["response_format"]={"type":"json_schema","json_schema":{"name":"observation","schema":schema}}
    req=Request(endpoint,data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"})
    with urlopen(req,timeout=45) as response:
        return json.load(response)["choices"][0]["message"]["content"]

def run(endpoint):
    for field, source, expected in json.loads(Path("cases.json").read_text()):
        row={"field":field,"expected":expected}
        for key,prompt in [("before",f"{source} What is the {field}?"),("after",f"Extract the {field} from the source. Return only the value, lowercase, numbers as digits. If absent say unknown. Source: {source}")]:
            answer=ask(endpoint,prompt)
            row[key]={"prompt":prompt,"answer":answer,"exact_match":answer.strip().casefold()==expected.casefold()}
        print(json.dumps(row),flush=True)
    schema={"type":"object","properties":{"value":{"type":"string"}},"required":["value"],"additionalProperties":False}
    answer=json.loads(ask(endpoint,"Return the observed status in value as a string. HTTP status was 204.",schema))
    if set(answer)!={"value"} or not isinstance(answer["value"],str):
        raise ValueError("Invalid response")
    print(json.dumps({"validated_model_response":answer}),flush=True)

if __name__=="__main__":
    run(sys.argv[1])
