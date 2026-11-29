# Web Scraping in the Era of LLM and Agentic AI

## 1. The Past

### 1.a. Old School Approach for Web Scraping

A long long time ago in a galaxy far far away, a web scraping Jedi will analyze the target website and figure out the best way to crawl the website as efficient as possible while getting as many relevant data records as possible. The Jedi Knights will then implement the crawling and data extraction code with their ~~light saber~~ bare hand.

Efficiency of a web scraping is measured in:
1. the number of HTTP requests
2. whether browser rendering is used or not

A good web crawling strategy:
- should be able to collect all required data records and data fields
- whenever possible, use an endpoint that will provide data directly instead of crawling the HTML pages
- use sitemap if possible to minimize the number of requests- avoid crawling the detail pages if all required data are already available in the listing pages
- avoid using browser rendering when using raw HTTP response is enough

A good web data extraction approach:
- should be able to extract data correctly given various cases e.g. page layout variations (products with discount, products out of stock, etc.)

### 1.b. Old AI Approaches for Web Scraping

1. **Wrapper induction (supervised machine learning)**: extraction rules automatically generated based on a set of labelled examples (web page => extracted data).
2. **Automatic extraction**: heuristic extraction rules, computer vision techniques, etc.

### 1.c. Challenges

1. The old school approach is often the most efficient approach when the web scraper is executed. But to develop the web scraper itself, it will require some web scraping Jedi's manhours. Moreover, the web scraper can break when there is change in the target website.
2. The old AI approaches rarely works well
    a. mostly they can only handle the data extraction part, and sometimes not really good at that
    b. wrapper induction approach requires a representative set of labelled examples
    c. automatic extraction approach often requires browser rendering
    d. sometimes the most efficient way to crawl and extract the data is not by utilizing the "visible" HTML, but by utilizing the data hidden either in the HTML or in an endpoint.
3. Extracting structured data from free-from text (such as product's description), PDF, and images are not generally supported in the traditional web scraping approach.

## 2. A New Approach: The Rise of LLM and Agentic AI

### 2.a. Web Scraping with Agentic AI

- Now, a web scraping Jedi can be replaced with ~~a droid~~ an AI agent.
- Simply tell the agent to develop the web scraper. It will analyze the target website, figure out the best crawling approach, and implement the code.
- Cheaper than live-extraction using LLM prompt.
- Same weakness as the old school approach: will break when there are website changes, but we can setup proper monitoring and auto-healing.
- Use [web-poet's page object testing](https://web-poet.readthedocs.io/en/stable/page-objects/testing.html) so AI can verify its own work.

### 2.b. Web Scraping with LLM

1. Define output schema
2. Extract relevant texts from the HTML
3. Input = output schema + texts, prompt LLM to extract data

Useful libraries
1. [Marvin](https://askmarvin.ai/)
2. [Instructor](https://python.useinstructor.com/)

Extracting structured data from free-form text is no longer a difficult task.

## 3. Demo

### 3.a. Tech Stack

* Python
* [Scrapy](https://www.scrapy.org/)
* [web-poet](https://web-poet.readthedocs.io/en/stable/)
* [Zyte Agentic Skills](https://github.com/zytedata/skills)

### 3.b. Websites to Scrape

* [Data Referensi Pendidikan Kemendikdasmen](https://referensi.data.kemendikdasmen.go.id/)
* [Events in Yogyakarta](https://visitingjogja.jogjaprov.go.id/event-agenda-pariwisata-jogja/) for structured data extraction from free-form text.

