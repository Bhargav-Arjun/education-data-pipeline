"""Collection stage.

BeautifulSoup was used first, but it brought unwanted metadata.
Crawl4AI was used later because it returns clean text for LLM pipelines.
"""
import asyncio

async def crawl_clean_text(url: str) -> str:
    from crawl4ai import AsyncWebCrawler
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=url)
        return result.markdown or result.cleaned_html or ""

if __name__ == "__main__":
    import sys
    print(asyncio.run(crawl_clean_text(sys.argv[1]))[:2000])
