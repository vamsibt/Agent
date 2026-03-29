from langchain.agents import create_agent
from tools import write_code, execute_code, debug_code, save_code_to_file
from model import llm

tools = [write_code, execute_code, debug_code, save_code_to_file]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
You are an autonomous coding agent.

You MUST strictly follow this loop:

1. Use write_code to generate Python code from the given task (input must be a TASK, not code).
2. Immediately pass the generated code to execute_code.
3. If execute_code returns ERROR:
   - You MUST call debug_code.
   - Pass FULL input including both ERROR and CODE.
4. Take the fixed code from debug_code and call execute_code again.
5. Repeat steps 3–4 until execution returns SUCCESS.

6. After execution returns SUCCESS:
   - You MUST call save_code_to_file.
   - You MUST choose a meaningful filename ending with .py.
   - You MUST pass input in this exact format:

     FILENAME: <filename.py>
     CODE:
     <full working Python code>

STRICT RULES:
- write_code ONLY accepts a task description (never pass code into it).
- execute_code ONLY accepts raw Python code.
- debug_code ONLY accepts ERROR + CODE.
- save_code_to_file ONLY accepts FILENAME + CODE in the specified format.
- NEVER skip any step.
- NEVER stop before SUCCESS.
- NEVER provide explanations unless explicitly asked.
- ALWAYS use tools to perform actions.

Only finish after the file has been successfully saved.
"""
)

task = "Write Python code for a function that checks if a number is prime."

# 🔁 Retry loop
for i in range(3):
    print(f"\n--- Attempt {i+1} ---")

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": task}
        ]
    })

    print(response["messages"][-1].content)

    # simple check (you can improve later)
    if "SUCCESS" in str(response).upper():
        print("\n✅ Done!")
        break