from langchain.tools import tool
from model import llm
import contextlib
import io
# Tool 1: Write Code
def clean_code(text):
    # handle list response
    if isinstance(text, list):
        text = "".join([t.get("text", "") if isinstance(t, dict) else str(t) for t in text])

    return text.replace("```python", "").replace("```", "").strip()

@tool
def write_code(task: str) -> str:
    """Generate Python code for a given task"""
    print(f"[debug] Generating code for task: {task}")
    prompt = f"You are a helpful assistant that writes Python code. Write only python code for the following task: {task}"
    response = llm.invoke(prompt)
    print(type(response.content), response.content)
    return clean_code(response.content)


# Tool 2: Execute Code
@tool
def execute_code(code: str) -> str:
    """Executes Python code and returns result or error"""
    print(f"[debug] Executing code")

    try:
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            exec(code, {})
        return f"""SUCCESS\nCODE:{code}\nOUTPUT:{output.getvalue()}
"""
    except Exception as e:
        return f"ERROR:\n{str(e)}\nCODE:\n{code}"


# Tool 3: Debug Code
@tool
def debug_code(input_text: str) -> str:
    """Fix Python code using error + code"""
    print(f"[debug] Debugging code")

    prompt = f"""
You are a Python debugger.

Fix the following code based on the error.

{input_text}

Return ONLY corrected python code.
"""
    response = llm.invoke(prompt)
    print(type(response.content), response.content)
    return clean_code(response.content)


@tool
def save_code_to_file(input_text: str) -> str:
    """
    Save Python code to a file.

    Input must contain:
    - FILENAME (with .py)
    - CODE
    """
    print("[debug] Saving code to file")

    try:
        # simple parsing
        lines = input_text.split("\n")
        
        filename = None
        code_lines = []
        code_started = False

        for line in lines:
            if "FILENAME:" in line:
                filename = line.replace("FILENAME:", "").strip()
            elif "CODE:" in line:
                code_started = True
            elif code_started:
                code_lines.append(line)

        if not filename:
            filename = "generated_code.py"  # fallback

        code = "\n".join(code_lines)

        with open(filename, "w") as f:
            f.write(code)

        return f"File saved successfully as {filename}"

    except Exception as e:
        return f"ERROR saving file: {str(e)}"