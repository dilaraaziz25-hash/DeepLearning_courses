from anthropic import Anthropic
from typing import Optional, Union, Dict
from mcp.types import Tool, PromptMessage, TextContent


class Bedrock:
    def __init__(self, model_id: str):
        self.client = Anthropic()
        self.model_id = model_id

    def add_user_message(self, messages: list, content: Union[str, list]):
        if isinstance(content, str):
            user_message = {"role": "user", "content": content}
        else:
            user_message = {"role": "user", "content": content}
        messages.append(user_message)

    def add_assistant_message(self, messages: list, content: Union[str, list]):
        if isinstance(content, str):
            assistant_message = {"role": "assistant", "content": content}
        else:
            assistant_message = {"role": "assistant", "content": content}
        messages.append(assistant_message)

    def chat(
        self,
        messages: list,
        system: Optional[str] = None,
        temperature: float = 1.0,
        stop_sequences: list = [],
        tools: Optional[list[Tool]] = None,
        tool_choice: str = "auto",
        text_editor: Optional[str] = None,
        thinking: bool = False,
    ) -> dict:
        params = {
            "model": self.model_id,           # not "modelId"
            "max_tokens": 1000,
            "messages": messages,
            "temperature": temperature,
            "stop_sequences": stop_sequences,
        }

        if system:
            params["system"] = system          # not [{"text": system}]

        all_tools = []
        if tools:
            all_tools = to_anthropic_tools(tools)

        if text_editor:
            all_tools.append({
                "type": text_editor,
                "name": "str_replace_based_edit_tool",
            })

        if all_tools:
            params["tools"] = all_tools
            if tool_choice == "auto":
                params["tool_choice"] = {"type": "auto"}
            elif tool_choice == "any":
                params["tool_choice"] = {"type": "any"}
            else:
                params["tool_choice"] = {"type": "tool", "name": tool_choice}

        if thinking:
            params["thinking"] = {
                "type": "enabled",
                "budget_tokens": 1024,         # minimum is 1024
            }
            params["temperature"] = 1          # required when thinking is enabled

        response = self.client.messages.create(**params)  # not client.converse()

        parts = response.content

        return {
            "parts": parts,
            "stop_reason": response.stop_reason,    # not response.get("stopReason")
            "text": "\n".join([
                p.text for p in parts if hasattr(p, "text")  # not if "text" in p
            ]),
        }


def to_anthropic_tools(tool_list: list[Tool]):
    return [
        {
            "name": tool.name,
            "description": tool.description,
            "input_schema": {               # not "inputSchema" / "toolSpec"
                "type": "object",
                "properties": tool.inputSchema["properties"],
                "required": tool.inputSchema.get("required", []),
            }
        }
        for tool in tool_list
    ]


def to_anthropic_messages(messages: list[PromptMessage]) -> list[Dict]:
    return [
        {"role": m.role, "content": m.content.text}  # not [{"text": ...}]
        for m in messages
        if isinstance(m.content, TextContent)
    ]
