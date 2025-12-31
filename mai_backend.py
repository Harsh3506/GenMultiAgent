from pydantic import BaseModel
from fastapi import FastAPI
from typing import List
from mai_agent import get_response_from_ai_agent

class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_prompt: str
    messages: List[str]                                                  
    allow_search: bool                                            
                                                                      
ALLOWED_MODEL_NAMES = ["gpt-4o-mini", "llama-3.3-70b-versatile"]    
app = FastAPI()             

@app.post("/chat")                           
def chat_endpoint(request: RequestState):            
   if request.model_name not in ALLOWED_MODEL_NAMES: 
         return {"error": "Model not allowed"}               
   
   llm_id=request.model_name
   provider=request.model_provider   
   query=request.messages[-1]
   allow_search=request.allow_search   
   system_prompt=request.system_prompt
   response=get_response_from_ai_agent(llm_id, query, allow_search, system_prompt, provider)
   return response

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=9999)