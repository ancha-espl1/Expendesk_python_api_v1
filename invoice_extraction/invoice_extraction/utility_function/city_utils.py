# invoice_extraction/utility_function/city_utils.py

import json
from openai import AsyncOpenAI


async def normalize_city(
    client: AsyncOpenAI,
    extracted_city: str,
    cities: list[dict],
    request_id: str,
) -> dict:
    """
    Fuzzy-matches an extracted city name against the DB city list using GPT.

    Returns:
      {"city_id": 5, "city_name": "Calcata", "matched_name": "Kolkata"}
      or
      {"city_id": None, "city_name": None, "matched_name": <extracted_city>}
    """
    if not extracted_city or not cities:
        return {"city_id": None, "city_name": None, "matched_name": extracted_city}

    city_list_str = "\n".join(
        f"  - city_id: {c['city_id']}, city_name: {c['city_name']}"
        for c in cities
    )

    prompt = f"""You are a city name matcher.

I extracted this city from an invoice: "{extracted_city}"

Below is a list of cities from our database:
{city_list_str}

Your job:
- Find the city in the list that best matches the extracted city name.
- Account for spelling variations, alternate names, transliterations, and OCR mistakes.
  Examples:
    "Kolkata"   matches "Calcata", "Calcutta", "Calcuta"
    "Mumbai"    matches "Bombay"
    "Bengaluru" matches "Bangalore"
    "Chennai"   matches "Madras"
- If a confident match exists, return ONLY this JSON:
  {{"city_id": <id>, "city_name": "<exact db spelling>", "matched_name": "{extracted_city}"}}
- If NO reasonable match exists, return ONLY:
  {{"city_id": null, "city_name": null, "matched_name": "{extracted_city}"}}

Return ONLY valid JSON. No explanation, no markdown, no extra text."""

    try:
        response = await client.chat.completions.create(
            model="gpt-5.4-mini",
            messages=[{"role": "user", "content": prompt}],
            max_completion_tokens=200,
            reasoning_effort="low",
        )

        raw = response.choices[0].message.content or ""

        # Strip markdown fences if present
        cleaned = raw.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("```")[1]
            if cleaned.startswith("json"):
                cleaned = cleaned[4:]
            cleaned = cleaned.strip()

        result = json.loads(cleaned)
        print(f"[{request_id}] City normalized: '{extracted_city}' → {result}")
        return result

    except json.JSONDecodeError as je:
        print(f"[{request_id}] City normalization JSON parse failed: {je}")
        return {"city_id": None, "city_name": None, "matched_name": extracted_city}
    except Exception as e:
        print(f"[{request_id}] City normalization failed for '{extracted_city}': {e}")
        return {"city_id": None, "city_name": None, "matched_name": extracted_city}