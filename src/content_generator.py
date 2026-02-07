import os
from pathlib import Path
from dotenv import load_dotenv
from anthropic import Anthropic
import logging

load_dotenv(Path(__file__).parent / ".env")


class ContentGenerator:
    def __init__(self):
        self.client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
        logging.basicConfig(level=logging.INFO)

    def generate(self, topic: str) -> str:
        """Generate LinkedIn post content for a single topic."""
        prompt = self._build_prompt(topic)
        response = self.client.messages.create(
            max_tokens=1024,
            model="claude-sonnet-4-5-20250929",
            messages=[{"role": "user", "content": prompt}]
        )
        return self.remove_unnecessary_content(response.content[0].text)

    def _build_prompt(self, topic: str) -> str:
        """Build the prompt for content generation."""
        return f"""You are writing a LinkedIn post for OrionX, an IT consulting firm focused on making business life easy.
Audience: Business owners, CEOs, COOs, and senior decision-makers (non-technical).
Tone: Clear, pragmatic, slightly opinionated, business-first. No hype. No buzzwords.
Topic: {topic}
Guidelines:
- Keep it concise and readable for LinkedIn
- Keep each paragraph short and simple to understand (1-2 sentences max)
- Start with a dramatic, attention-grabbing opening line that creates tension or challenges an assumption
- Focus on business reasons and impact, not technical details
- Be honest and critical. Avoid marketing language and buzzwords
- Write as someone who has seen this fail in real companies
- Use plain language executives relate to
- Do NOT use em dashes (—) anywhere in the post
- End with a thought-provoking question to drive engagement
Structure:
- Strong opening hook (1-2 punchy lines that stop the scroll)
- Brief context on why this matters to business leaders
- Key statistic that proves the problem is real
- 3 core reasons this problem occurs (with brief business impact for each)
- Practical ways leaders can avoid or fix this
- Closing question that invites reflection or discussion
Sources & Credibility:
- Search for and include real, reputable articles or studies to support key points
- Use sources such as Gartner, Flexera, McKinsey, Verizon, IBM, Forrester, Harvard Business Review, or similar
- Add direct links to those resources at the end
- Only include sources that genuinely support the claim
- Do not invent or guess references
Important constraints:
- Do NOT mention AI, prompts, or content generation
- Do NOT exaggerate statistics
- Do NOT turn this into a sales post
- Do NOT use em dashes
Output format:
- The polished LinkedIn post (ready to copy and publish)
- 5-7 recommended hashtags
- Do not include sources in the output
"""

    def remove_unnecessary_content(self, content: str) -> str:
        """Removes unnecessary items in the content"""
        to_remove = ["# LinkedIn Post", "---", "**Sources:**", "**Hashtags:**"]
        for item in to_remove:
            content = content.replace(item, "")

        return content.strip()