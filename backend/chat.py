from openai import OpenAI
from openai import (
    AuthenticationError,
    PermissionDeniedError,
    RateLimitError,
    BadRequestError,
    APIConnectionError,
    InternalServerError
)

client = OpenAI()

def ask_gpt(messages: list[str]) -> str:
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )
        return response.choices[0].message.content

    except AuthenticationError:
        raise RuntimeError("OPENAI_AUTH_ERROR")

    except PermissionDeniedError as e:
        if "unsupported_country" in str(e):
            raise RuntimeError("OPENAI_REGION_BLOCKED")
        raise RuntimeError("OPENAI_PERMISSION_DENIED")

    except RateLimitError:
        raise RuntimeError("OPENAI_RATE_LIMIT")

    except BadRequestError:
        raise RuntimeError("OPENAI_BAD_REQUEST")

    except APIConnectionError:
        raise RuntimeError("OPENAI_CONNECTION_ERROR")

    except InternalServerError:
        raise RuntimeError("OPENAI_SERVER_ERROR")

    except Exception as e:
        raise RuntimeError(f"OPENAI_UNKNOWN_ERROR: {e}")
