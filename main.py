import asyncio
import argparse
import sys
import os
from typing import List, Dict
from pydantic import create_model, Field

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from scraper import AutonomousScraper

def create_dynamic_schema(fields: List[str]) -> type:
    """
    Creates a Pydantic model dynamically based on a list of field names.
    Assumes all fields are strings for simplicity in this CLI.
    """
    field_definitions = {
        field: (str, Field(..., description=f"The {field} found on the page"))
        for field in fields
    }
    return create_model('DynamicSchema', **field_definitions)

async def run_scraper(url: str, fields: List[str]):
    scraper = AutonomousScraper()
    Schema = create_dynamic_schema(fields)
    
    result = await scraper.scrape(url, Schema)
    print(result.model_dump_json(indent=2))

def main():
    parser = argparse.ArgumentParser(description="Autonomous Scraper CLI")
    parser.add_argument("url", help="The URL to scrape")
    parser.add_argument("--fields", nargs="+", help="List of fields to extract (e.g. title price description)", required=True)
    
    args = parser.parse_args()
    
    asyncio.run(run_scraper(args.url, args.fields))

if __name__ == "__main__":
    main()
