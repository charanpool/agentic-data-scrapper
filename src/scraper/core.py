import asyncio
from typing import Type, TypeVar, Optional
from pydantic import BaseModel
import html2text
from playwright.async_api import async_playwright
from .llm import LLMExtractor

T = TypeVar("T", bound=BaseModel)

class AutonomousScraper:
    def __init__(self, api_key: str = None, model: str = "gpt-4o"):
        self.extractor = LLMExtractor(api_key=api_key, model=model)
        self.h2t = html2text.HTML2Text()
        self.h2t.ignore_links = False
        self.h2t.ignore_images = True
        self.h2t.body_width = 0  # No wrapping

    async def scrape(self, url: str, schema: Type[T]) -> T:
        """
        Navigates to the URL, converts content to markdown, and extracts data according to the schema.
        """
        print(f"Scraping {url}...")
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
            )
            page = await context.new_page()
            
            try:
                await page.goto(url, wait_until="domcontentloaded")
                # Wait a bit for dynamic content if necessary, or use specific selectors if we knew them.
                # For autonomous scraping, we might just wait for network idle or a fixed timeout.
                await page.wait_for_load_state("networkidle", timeout=10000)
            except Exception as e:
                print(f"Warning during navigation: {e}")

            content = await page.content()
            await browser.close()

        # Convert HTML to Markdown to reduce tokens and noise
        markdown_content = self.h2t.handle(content)
        
        # In a real 2TB/day scenario, we would chunk this content or use a sliding window if it's too large.
        # For now, we assume the relevant content fits in context.
        # We might want to truncate extremely long headers/footers in a more advanced version.
        
        print("Extracting data with LLM...")
        return self.extractor.extract(markdown_content, schema)
