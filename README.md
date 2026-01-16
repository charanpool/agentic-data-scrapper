# Agentic Data Scraper/Cleaner

An open-source "Autonomous Scraper" that uses LLMs to adapt to website layout changes automatically without manual rule updates.

## Core Philosophy

Traditional web scrapers rely on brittle CSS selectors or XPath queries. When a website updates its layout, these scrapers break. This project leverages Large Language Models (LLMs) to understand the semantic structure of a webpage and extract data based on meaning rather than markup position.

This project is intentionally kept simple and lightweight.

## Features

- **Adaptive Extraction**: Define *what* you want (Schema), not *where* it is.
- **Layout Agnostic**: Works across different designs of the same site or even different sites with similar content.
- **LLM Powered**: Uses OpenAI (or compatible) models to parse cleaned HTML/Markdown.
- **Type-Safe**: Uses `Pydantic` for schema validation and structured output.

## Installation

1. Clone the repository.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install
   ```
4. Set up your environment variables (see `.env.example`).

## Usage

### CLI

```bash
python main.py "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html" --fields name price description
```

### Python API

See `examples/basic_usage.py` for a full example.

```python
from scraper import AutonomousScraper
from pydantic import BaseModel

class Product(BaseModel):
    name: str
    price: str

scraper = AutonomousScraper()
product = await scraper.scrape(url, Product)
```

## Contributing

Contributions are welcome! Please read our [Contributing Guide](CONTRIBUTING.md) for details on the process for submitting pull requests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Scaling to 2TB/Day

To scale this architecture to handle massive throughput (like the 2TB/day referenced in the prompt), consider the following upgrades:

1.  **Distributed Queues**: Use Celery or Kafka to manage scraping tasks across a fleet of workers.
2.  **Browser Management**: Use a headless browser cluster (e.g., Selenium Grid or Playwright) or commercial scraping APIs to handle rendering and avoid blocking.
3.  **Context Optimization**: Instead of passing full page Markdown, implement a "Chunking & Reranking" step to only send relevant sections to the LLM to save tokens and cost.
4.  **Proxy Rotation**: Essential for high-volume scraping to avoid IP bans.
5.  **Storage**: Replace in-memory processing with a data lake (S3) + Data Warehouse (Snowflake/BigQuery) pipeline.
