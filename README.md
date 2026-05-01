Autonomous Agentic Debugger 🤖

An intelligent, self-healing code execution environment that utilizes LLMs to write, execute, and debug Python code autonomously. This project demonstrates an agentic workflow where the AI iterates through error tracebacks to find successful solutions to complex logic and mathematical tasks.  


Features 
1. Self-Healing Loop: The agent attempts to solve tasks up to 3 times. If an execution fails, it reads the Python traceback and rewrites the code to fix the error.  

2. Isolated Execution: Uses a subprocess bridge to run generated code locally and capture STDOUT and STDERR.  

3. Microservice Architecture: Built with a FastAPI backend for logic processing and a Streamlit frontend for real-time process visualization.  

4. Safety Guardrails: Implements a strict 5-second execution timeout to prevent infinite loops or system hangs during autonomous debugging.
    

The Architecture

The system operates across three distinct layers to ensure separation of concerns and scalability:

i) The Brain (LLM): Powered by llama-3.3-70b-versatile via Groq, responsible for code generation and error analysis.  

ii) The Engine (FastAPI): Manages the recursive logic, file I/O for temporary scripts, and subprocess handling.  

iii) The Interface (Streamlit): Provides a transparent view of the agent's "internal monologue," showing every code attempt, error, and successful output.  


 Tech Stack 🛠️
 
Language: Python 3.14  

APIs: Groq (LLM Inference)  

Frameworks: FastAPI, Streamlit  

Libraries: httpx, pydantic, langchain_groq, python-dotenv


  
Getting Started
1. Prerequisites

Ensure you have a .env file in the root directory with your API credentials:

Code snippet
GROQ_API_KEY=your_groq_key_here

2. Run the Backend 

Bash
python3 coder.py

3. Run the Frontend 

In a new terminal window:

Bash
streamlit run ui.py


⚠️ Safety Warning
This application executes AI-generated code locally on your machine. While it includes a 5-second timeout, it should be used in a restricted environment as the agent has the capability to write and execute system-level Python commands.
