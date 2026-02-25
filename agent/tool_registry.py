from agent.tools.bases import BaseTool


class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, BaseTool] = {}

    def register(self, tool: BaseTool) -> None:
        self._tools[tool.name] = tool

    def get_schemas(self) -> list[dict]:
        return [tool.to_schema() for tool in self._tools.values()]

    def run(self, name: str, args: dict) -> str:
        tool = self._tools.get(name)
        if not tool:
            return f"Tool '{name}' no encontrada."
        return tool.run(**args)