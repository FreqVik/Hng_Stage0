from fastapi import APIRouter, HTTPException
from app.schemas import ReqResponse
from datetime import datetime
import httpx

router = APIRouter()
CATFACT_URL = "https://catfact.ninja/fact"

@router.get("/me", response_model=ReqResponse)
async def get_user_profile():
    """
    Returns user info along with a random cat fact.
    Handles API timeouts and errors gracefully.
    """
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(CATFACT_URL)
            response.raise_for_status()
            data = response.json()
            fact = data.get("fact", "Cats are amazing creatures!")
    except httpx.TimeoutException:
        fact = "The Cat Facts API took too long to respond. Cats probably knocked over the router."
    except httpx.RequestError as e:
        fact = f"Could not fetch cat fact due to a network issue: {e}."
    except httpx.HTTPStatusError as e:
        fact = f"Cat Facts API returned an error ({e.response.status_code})."
    except Exception:
        fact = "An unexpected error occurred while fetching a cat fact."

    return ReqResponse(
        status="success",
        user={
            "email": "ucodimmegwa@gmail.com",
            "name": "Odimmegwa Victor Uchechukwu",
            "stack": "Python/FastAPI, JS/NodeJS & NestJS"
        },
        timestamp=datetime.utcnow().isoformat(),
        fact=fact
    )
