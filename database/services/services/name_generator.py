import logging
import re
from openai import AsyncOpenAI
from config import AI_API_KEY, AI_API_URL, AI_MODEL
from services.fallback_generator import generate_fallback_names

logger = logging.getLogger(__name__)

async def generate_business_names(user_name, keyword, category, previous_names):
    """Generate 4 business names via AI, with fallback."""
    previous_str = ", ".join(previous_names) if previous_names else "None"
    
    system_prompt = """You are an expert business naming consultant. Generate exactly 4 unique, memorable, professional business names for the user's selected business category. Use the user's name and brand keyword naturally where appropriate. Do not simply combine words mechanically. Avoid existing famous brands. Avoid duplicates from the previous list. Return ONLY the 4 names in a clean numbered format (1. Name, 2. Name, etc.). Do not include explanations."""
    
    user_prompt = f"""User's name: {user_name}
Brand keyword: {keyword}
Business category: {category}
Previously generated names (DO NOT reuse): {previous_str}

Generate exactly 4 NEW business names."""
    
    try:
        client = AsyncOpenAI(api_key=AI_API_KEY, base_url=AI_API_URL)
        response = await client.chat.completions.create(
            model=AI_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.9,
            max_tokens=200,
        )
        text = response.choices[0].message.content.strip()
        
        # Parse numbered lines
        names = []
        for line in text.split("\n"):
            line = line.strip()
            match = re.match(r'^\d+[\.\)]\s*(.+)', line)
            if match:
                name = match.group(1).strip().strip('"').strip("'")
                if name and name not in previous_names and name not in names:
                    names.append(name)
        
        # If parsing fails or insufficient, use fallback
        if len(names) < 4:
            logger.warning(f"AI returned only {len(names)} valid names, supplementing with fallback")
            fallback = generate_fallback_names(user_name, keyword, category, previous_names + names, 4 - len(names))
            names.extend(fallback)
        
        return names[:4]
        
    except Exception as e:
        logger.error(f"AI generation failed: {e}")
        return generate_fallback_names(user_name, keyword, category, previous_names, 4)
