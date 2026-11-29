from typing import Dict,Any

class ToolExecutor:
    def __init__(self):
        self.tools: Dict[str, Dict[str, Any]] = {}

    def register_tool(self, name: str, description: str, func: callable):
        if name in self.tools:
            print(f"Tool already registered: '{name}', will be covered later")
        self.tools[name] = {"description": description, "func": func}
        print(f"工具 '{name}' 已注册。")

    def get_tool(self, name: str):
        return self.tools.get(name, {}).get("func")

    def getAvailableTools(self)->str:
        return "\n".join([
            f"- {name}: {info['description']}" for name, info in self.tools.items()
        ])