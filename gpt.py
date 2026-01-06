# gpt_service.py
from openai import OpenAI
from typing import List, Dict, Optional, Any

from constants import (
    GPT_MODEL,
    GPT_TEMPERATURE,
    GPT_MAX_TOKENS,
    SYSTEM_PROMPT_TEMPLATE,
    USER_INSTRUCTIONS,
    GPT_ERROR_MESSAGES
)

client = OpenAI()  


def create_system_prompt(context_data: str) -> str:
    """
    Format the system prompt with context for GPT.
    """
    return SYSTEM_PROMPT_TEMPLATE.format(context_data=context_data)


def create_user_prompt(template_name: str, **kwargs) -> str:
    """
    Fill in the user instruction template with dynamic data.
    """
    if template_name not in USER_INSTRUCTIONS:
        return GPT_ERROR_MESSAGES.get("invalid_query", "Invalid query template.")
    return USER_INSTRUCTIONS[template_name].format(**kwargs)


def call_openai_api(
    messages: Optional[List[Dict[str, str]]] = None,
    prompt: Optional[str] = None,
    model: str = GPT_MODEL,
    temperature: float = GPT_TEMPERATURE,
    max_tokens: Optional[int] = GPT_MAX_TOKENS
) -> Dict[str, Any]:
    
    try:
        if messages is None:
            if prompt is None:
                return {"success": False, "error": "Either messages or prompt must be provided"}
            messages = [{"role": "user", "content": prompt}]

        api_params = {
            "model": model,
            "messages": messages,
            "temperature": temperature
        }

        if max_tokens is not None:
            api_params["max_tokens"] = max_tokens

        response = client.chat.completions.create(**api_params)
        content = response.choices[0].message.content.strip()

        return {"success": True, "content": content, "raw_response": response}

    except Exception as e:
        return {"success": False, "error": str(e), "content": None}


def ask_gpt(context_data: str, template_name: str, **kwargs) -> Dict[str, Any]:
  
    system_prompt = create_system_prompt(context_data)
    user_prompt = create_user_prompt(template_name, **kwargs)

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]

    return call_openai_api(messages=messages)
