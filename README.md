# Education Domain Data Pipeline

This work was done earlier during my startup attempt and uploaded to GitHub later for documentation.

A data pipeline built during my startup work on an education domain model. The goal was to collect question-answer data, clean and label it, and fine-tune a small open-source model for exam-style questions.

## Dataset note
The full 1.5M record dataset is not included in this repo because of size and source restrictions on question papers. A small sample is provided in `data/sample.jsonl` to show the schema and format used.

## Data sources
- JEE, EAMCET and 10th standard question papers
- Last 3-4 years, across different subjects, boards and platforms
- Sites where question-answer pairs were available

## Workflow
Collect -> Label -> Clean with Crawl4AI -> Deduplicate -> Q&A format -> SFT -> RAG experiment

### 1. Collection
I first used BeautifulSoup, but the scraped data contained unwanted metadata. I then moved to Crawl4AI, a scraping tool built for LLMs, because it returns mostly clean text.

### 2. Labelling
Each record was labelled by subject, year and board, and organised as PDFs / structured records.

### 3. Cleaning and data quality
- Remove extra spaces
- Handle unfilled columns by removing the field or setting it to NULL instead of leaving it empty
- Remove exact duplicates using Pandas `drop_duplicates`
- Semantic deduplication / search experiments using FAISS
- Contamination check: test data was kept separate from training data

Example: in a 20,000 record file, after dropping duplicates roughly 15,000-16,000 records remained.

Final dataset: 1.5M records.

### 4. Dataset format
SFT needs question-answer format, so only labelled question-answer pairs were used. Finding answers was the hardest part. Questions were easy to collect, correct answers were not.

### 5. Fine-tuning
- Base model: Llama 7B from Hugging Face
- Method: QLoRA / LoRA adapters with SFT
- Base weights were frozen, only adapters were trained
- Trained on Google Colab GPU, processing the dataset batch-wise
- Training took around 7-8 hours
- Held out 20% as test data first, then trained on the remaining 80%

### 6. Why RAG was added
Fine-tuning every time needed GPU credits and waiting for huge labelled data. RAG was added as an experiment using a vector DB and semantic search.

RAG does not increase model knowledge. It only retrieves relevant data and helps the model answer.

## Limitations
- Data was not 100% perfect
- Question-answer pairs were hard to collect at scale
- Limited GPU credits for repeated fine-tuning
- Small model, so answer quality had limits

## Tech used
Python, Crawl4AI, Scrapy, BeautifulSoup, Selenium, Pandas, FAISS, Hugging Face, QLoRA, LoRA, SFT, RAG, Git/GitHub
