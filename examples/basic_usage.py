import asyncio
import os
import sys

# Add the src directory to the path so we can import the module
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from pydantic import BaseModel, Field
from scraper import AutonomousScraper

# Define the schema for the data we want to extract
class Product(BaseModel):
    name: str = Field(..., description="The name of the product")
    price: str = Field(..., description="The price of the product including currency symbol")
    description: str = Field(..., description="A brief description of the product")
    rating: float = Field(default=0.0, description="The rating of the product if available")

async def main():
    # Initialize the scraper
    # Make sure OPENAI_API_KEY is set in your environment or .env file
    scraper = AutonomousScraper()

    # Example URL (You can change this to a real e-commerce product page)
    # For demonstration, we'll use a site that is likely to have this info or just a generic one.
    # Since I cannot predict a stable live URL that won't block bots, 
    # I'll use a placeholder URL. Ideally, point this to a test site like 'http://books.toscrape.com/'
    
    url = "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    
    try:
        result = await scraper.scrape(url, Product)
        print("\n--- Extracted Data ---")
        print(result.model_dump_json(indent=2))
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
