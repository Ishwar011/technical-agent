# async def generate_code(task: str):

#     return {
#         "language": "python",
#         "code": f"# Code for: {task}",
#         "dependencies": [],
#         "explanation": "Generated placeholder code"
#     }

from utils_llm import ask_llm


async def generate_code(
    task: str,
    language: str = "Python"
):

    # Normalize language input
    language = language.strip()

    # Auto-detect language only if Python/default is selected
    if language.lower() == "python":

        task_lower = task.lower()

        if "java" in task_lower:
            language = "Java"

        elif "c++" in task_lower or "cpp" in task_lower:
            language = "C++"

        elif "javascript" in task_lower or "js" in task_lower:
            language = "JavaScript"

        elif "c#" in task_lower:
            language = "C#"

        elif "go" in task_lower:
            language = "Go"

        elif "rust" in task_lower:
            language = "Rust"

        elif " c " in f" {task_lower} ":
            language = "C"

        else:
            language = "Python"

    prompt = f"""
Generate production-ready {language} code.

Task:
{task}

Requirements:
1. Use only {language}
2. Follow best coding practices
3. Add comments where necessary
4. Use proper naming conventions
5. Return only the code

"""

    code = await ask_llm(prompt)

    return {
        "language": language,
        "code": code,
        "dependencies": [],
        "explanation": f"Generated {language} code"
    }