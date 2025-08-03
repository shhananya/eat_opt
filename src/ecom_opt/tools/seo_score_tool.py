from crewai.tools import BaseTool
from typing import Type, Optional
from pydantic import BaseModel, Field
from bs4 import BeautifulSoup
import requests
import re

# --- Input Schema ---
class SeoScoreToolInput(BaseModel):
    url: str = Field(..., description="URL of the page to score.")
    keyword: Optional[str] = Field("", description="Keyword to check in SEO elements.")

# --- Tool Class ---
class SeoScoreTool(BaseTool):
    name: str = "SEO Scoring Tool"
    description: str = "Evaluates the SEO score of a webpage using basic on-page checks"
    args_schema: Type[BaseModel] = SeoScoreToolInput

    def _run(self, url: str, keyword: str = "") -> str:
        try:
            response = requests.get(url, timeout=5)
            soup = BeautifulSoup(response.text, "html.parser")
            score = 0
            checks = {}

            title = soup.title.string if soup.title else ""
            if keyword.lower() in title.lower():
                score += 10
                checks["Title"] = "✅ Keyword in title"
            else:
                checks["Title"] = "❌ Keyword missing in title"

            meta_desc = soup.find("meta", attrs={"name": "description"})
            if meta_desc and keyword.lower() in meta_desc.get("content", "").lower():
                score += 10
                checks["Meta Description"] = "✅ Keyword in meta description"
            else:
                checks["Meta Description"] = "❌ Keyword missing in meta description"

            h1 = soup.find("h1")
            if h1 and keyword.lower() in h1.text.lower():
                score += 10
                checks["H1 Tag"] = "✅ Keyword in H1"
            else:
                checks["H1 Tag"] = "❌ Keyword missing in H1"

            img_tags = soup.find_all("img")
            alt_tags = [img.get("alt", "") for img in img_tags]
            if all(alt_tags):
                score += 10
                checks["Alt Tags"] = "✅ All images have alt tags"
            else:
                checks["Alt Tags"] = "❌ Some images missing alt tags"

            parsed_url = url.lower()
            if keyword.lower() in parsed_url:
                score += 10
                checks["URL"] = "✅ Keyword in URL"
            else:
                checks["URL"] = "❌ Keyword missing in URL"

            all_text = soup.get_text()
            word_count = len(re.findall(r'\w+', all_text))
            keyword_count = all_text.lower().count(keyword.lower())
            density = (keyword_count / word_count) * 100 if word_count else 0
            if 1 <= density <= 3:
                score += 10
                checks["Keyword Density"] = f"✅ {density:.2f}%"
            else:
                checks["Keyword Density"] = f"❌ {density:.2f}%"

            return f"SEO Score: {score}/60\nDetails:\n" + "\n".join([f"{k}: {v}" for k, v in checks.items()])
        except Exception as e:
            return f"Error occurred: {str(e)}"
