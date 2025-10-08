"""
Groq LLM client for prompt engineering
PRODUCTION-READY: Real API calls, no mocks
"""

from groq import Groq
import json
import os
from typing import Dict, Any, Optional
from ..constants import (
    LIFE_STORY_SYSTEM_PROMPT,
    COUPLES_SYSTEM_PROMPT,
    COVERUP_SYSTEM_PROMPT,
    EXTEND_SYSTEM_PROMPT,
    SWAP_SYSTEM_PROMPT,
    FONT_SYSTEM_PROMPT,
    FREESTYLE_SYSTEM_PROMPT,
    IDEAS_SYSTEM_PROMPT,
    WEIRD_SYSTEM_PROMPT,
    CAREER_SYSTEM_PROMPT
)


class GroqClient:
    """Groq LLM client for tattoo prompt engineering"""
    
    def __init__(self):
        self.client = Groq(api_key=os.getenv('GROQ_API_KEY'))
        self.model = "openai/gpt-oss-120b"
    
    async def engineer_prompt(
        self,
        user_request: str,
        generator_type: str,
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Engineer a detailed prompt from user request with safety checks
        
        Args:
            user_request: User's tattoo description
            generator_type: One of 10 generator types
            context: Additional context (style, mood, placement, etc.)
        
        Returns:
            {
                "reasoning": "Detailed analysis...",
                "prompt": "Engineered prompt for Stability AI...",
                "tool": "generate-image-sd35" (or other tool),
                "blocked": False (or True if safety issue)
            }
        """
        
        system_prompt = self._get_system_prompt(generator_type)
        user_message = self._build_user_message(user_request, context)
        
        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=1,
                max_completion_tokens=4096,
                top_p=1,
                reasoning_effort="medium",
                stream=False
            )
            
            response_text = completion.choices[0].message.content
            
            try:
                response_json = json.loads(response_text)
                
                if not response_json.get("prompt"):
                    return {
                        "reasoning": response_json.get("reasoning", "Request blocked for safety"),
                        "prompt": "",
                        "tool": None,
                        "blocked": True
                    }
                
                return {
                    "reasoning": response_json.get("reasoning", ""),
                    "prompt": response_json.get("prompt", ""),
                    "tool": response_json.get("tool", "generate-image-sd35"),
                    "blocked": False
                }
                
            except json.JSONDecodeError:
                return {
                    "reasoning": "LLM response processing",
                    "prompt": response_text,
                    "tool": "generate-image-sd35",
                    "blocked": False
                }
                
        except Exception as e:
            raise Exception(f"Groq API error: {str(e)}")
    
    def _get_system_prompt(self, generator_type: str) -> str:
        """Get specialized system prompt for each generator"""
        
        prompts = {
            "life-story": LIFE_STORY_SYSTEM_PROMPT,
            "couples": COUPLES_SYSTEM_PROMPT,
            "coverup": COVERUP_SYSTEM_PROMPT,
            "extend": EXTEND_SYSTEM_PROMPT,
            "swap": SWAP_SYSTEM_PROMPT,
            "font": FONT_SYSTEM_PROMPT,
            "freestyle": FREESTYLE_SYSTEM_PROMPT,
            "ideas": IDEAS_SYSTEM_PROMPT,
            "weird": WEIRD_SYSTEM_PROMPT,
            "career": CAREER_SYSTEM_PROMPT
        }
        
        return prompts.get(generator_type, FREESTYLE_SYSTEM_PROMPT)
    
    def _build_user_message(
        self, 
        user_request: str, 
        context: Optional[Dict[str, Any]] = None
    ) -> str:
        """Build complete user message with context"""
        
        message_parts = [user_request]
        
        if context:
            if context.get('style'):
                message_parts.append(f"Style: {context['style']}")
            if context.get('mood'):
                message_parts.append(f"Mood: {context['mood']}")
            if context.get('placement'):
                message_parts.append(f"Placement: {context['placement']}")
            if context.get('size'):
                message_parts.append(f"Size: {context['size']}")
            if context.get('color_preference'):
                message_parts.append(f"Color: {context['color_preference']}")
        
        return " | ".join(message_parts)
