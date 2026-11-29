# This is a sample Python script.
from DuoAgentsLLM import DuoAgentsLLM
from ReActAgent import ReActAgent
from ToolExecutor import ToolExecutor
from tools import search

def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press ⌘F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    llm = DuoAgentsLLM()
    toolExecutor = ToolExecutor()
    toolExecutor.register_tool("webSearch", "网页搜索工具", search)
    reAct = ReActAgent(llm, toolExecutor)

    print_hi('DuoAgentsLLM')
    reAct.run("华为的最新款手机是什么？")
