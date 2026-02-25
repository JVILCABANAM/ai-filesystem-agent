import json
from openai import OpenAI
from agent.tool_registry import ToolRegistry


class Agent:
    def __init__(self, client: OpenAI, registry: ToolRegistry, system_prompt: str):
        self.client = client
        self.registry = registry
        self.messages: list[dict] = [
            {"role": "system", "content": system_prompt}
        ]

    def chat(self, user_input: str) -> str:
        self.messages.append({"role": "user", "content": user_input})

        while True:
            response = self.client.responses.create(
                model="gpt-4o-mini",
                input=self.messages,
                tools=self.registry.get_schemas(),
            )

            self.messages += response.output
            tool_called = False

            for output in response.output:
                if output.type == "function_call":
                    args = json.loads(output.arguments)
                    result = self.registry.run(output.name, args)

                    print(f"  ⚙️  [{output.name}] → {result[:80]}...")

                    self.messages.append({
                        "type": "function_call_output",
                        "call_id": output.call_id,
                        "output": result,
                    })
                    tool_called = True

                elif output.type == "message":
                    return "\n".join(part.text for part in output.content)

            if not tool_called:
                return "Sin respuesta del modelo."