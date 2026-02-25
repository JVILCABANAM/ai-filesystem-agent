from openai import OpenAI
from dotenv import load_dotenv

from agent.agent import Agent
from agent.tool_registry import ToolRegistry
from agent.tools.filesystem import ListFilesTool, ReadFileTool, EditFileTool

load_dotenv()

SYSTEM_PROMPT = (
    "Eres un asistente experto en manejo de archivos. "
    "Eres conciso, hablas español y usas las herramientas disponibles cuando es necesario."
)

def build_agent() -> Agent:
    registry = ToolRegistry()
    registry.register(ListFilesTool())
    registry.register(ReadFileTool())
    registry.register(EditFileTool())

    return Agent(
        client=OpenAI(),
        registry=registry,
        system_prompt=SYSTEM_PROMPT,
    )


def main():
  

    print("🤖 AI Filesystem Agent — escribe 'salir' para terminar\n")
    agent = build_agent()

    while True:
        user_input = input("Tú: ").strip()

        if not user_input:
            continue
        if user_input.lower() in ("salir", "exit", "bye"):
            print("Hasta luego!")
            break

        response = agent.chat(user_input)
        print(f"Asistente: {response}\n")


if __name__ == "__main__":
    main()