import os
import subprocess
from fastapi import FastAPI, Form
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

app= FastAPI(title="Autonomous Coder")
llm= ChatGroq(model="llama-3.3-70b-versatile", api_key= os.getenv("GROQ_API_KEY"))

def run_python_code(code: str):
    try:
        with open("temp_script.py", "w") as f:
            f.write(code)

        result= subprocess.run(
            ["python3", 'temp_script.py'],
            capture_output=True, text=True, timeout=5
        )

        if result.returncode == 0:
            return {"status": "success", "output": result.stdout}
        else: 
            return {"status": "error", "output": result.stderr}
        
    except Exception as e:
        return {"status": "crash", "output": str(e)}
    
@app.post("/solve")
async def autonomous_solve(task: str= Form(...)):

    all_attempts=[]

    prompt= f" Write a Python script to solve this: {task}. ONLY output the code, no explanation."
    ai_code= llm.invoke(prompt).content.replace("```python","").replace("```","")

    for attempt in range(3):
        execution= run_python_code(ai_code)

        all_attempts.append({
            "code": ai_code,
            "output": execution['output'],
            "status": execution['status']
        })

        if execution["status"]=="success":
            return {"task": task, "history": all_attempts}
        
        error_msg= execution["output"]
        correction_prompt= f"The code failed with this error: {error_msg}\n\nOriginal Code:\n{ai_code}\n\nFix the code and output ONLY the new version."
        ai_code= llm.invoke(correction_prompt).content.replace("```python","").replace("```", "")
    
    return {"task": task, "history": all_attempts, "status": "failed"}

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)