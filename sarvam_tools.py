
import json
from circuit_engine import full_adder, calculate_voltage


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "full_adder",
            "description": (
                "Calculate expected full-adder outputs and "
                "compare them with reported physical outputs."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "integer", "enum": [0, 1]},
                    "b": {"type": "integer", "enum": [0, 1]},
                    "cin": {"type": "integer", "enum": [0, 1]},
                    "observed_sum": {
                        "type": "integer",
                        "enum": [0, 1]
                    },
                    "observed_carry": {
                        "type": "integer",
                        "enum": [0, 1]
                    }
                },
                "required": ["a", "b", "cin"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate_voltage",
            "description": (
                "Calculate potential difference using V = W/q. "
                "Use signed change in potential energy as work, "
                "or external work when kinetic energy is unchanged. "
                "Include every requested charge and preserve signs."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "work": {
                        "type": "number",
                        "description": "Work in joules"
                    },
                    "charges": {
                        "type": "array",
                        "items": {"type": "number"},
                        "description": "Signed charges in coulombs"
                    }
                },
                "required": ["work", "charges"],
                "additionalProperties": False
            }
        }
    }
]


FUNCTIONS = {
    "full_adder": full_adder,
    "calculate_voltage": calculate_voltage
}


def ask_tutor(client, messages):
    conversation = list(messages)
    tool_results = []

    for _ in range(4):
        response = client.chat.completions_v2(
            model="sarvam-105b-conversations",
            messages=conversation,
            tools=TOOLS,
            tool_choice="auto",
            max_tokens=500
        )

        message = response.choices[0].message
        calls = message.tool_calls or []

        if not calls:
            if not message.content:
                raise ValueError("Empty tutor response")

            return message.content, tool_results

        conversation.append({
            "role": "assistant",
            "content": message.content,
            "tool_calls": [
                {
                    "id": call.id,
                    "type": "function",
                    "function": {
                        "name": call.function.name,
                        "arguments": call.function.arguments
                    }
                }
                for call in calls
            ]
        })

        for call in calls:
            name = call.function.name

            try:
                arguments = json.loads(
                    call.function.arguments
                )

                if not isinstance(arguments, dict):
                    raise ValueError("Invalid tool arguments")

                if name not in FUNCTIONS:
                    raise ValueError("Unknown engineering tool")

                result = FUNCTIONS[name](**arguments)

                tool_results.append({
                    "tool": name,
                    "inputs": arguments,
                    "result": result
                })

                output = {"result": result}

            except (ValueError, TypeError, ArithmeticError) as error:
                output = {"error": str(error)}

            conversation.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": json.dumps(output)
            })

    raise RuntimeError("Tool call limit reached")
