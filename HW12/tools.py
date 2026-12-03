def add_numbers(a, b):
    """將兩個數字相加。"""
    if isinstance(a, bool) or isinstance(b, bool):
        raise ValueError("不接受布林值作為數字。")
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError("參數必須是數字。")
    return a + b


def run_tool(name, arguments):
    """只執行白名單內的工具。"""
    if name == "add_numbers":
        return {"result": add_numbers(arguments["a"], arguments["b"])}

    if name == "search_knowledge":
        from retrieval import search_knowledge
        return {"matches": search_knowledge(arguments["query"])}

    raise ValueError("不允許執行此工具：" + name)
