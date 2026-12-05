import argparse

import html_text
import instructor
import requests
from dotenv import load_dotenv
from pydantic import BaseModel


load_dotenv(".env", verbose=True, override=True)
MODEL = "openai/gpt-6-luna"


class Event(BaseModel):
    url: str
    event_name: str
    start_time: str | None
    end_time: str | None
    posted_date: str | None
    location: str | None
    fee: str | None
    text: str


def main():
    parser = argparse.ArgumentParser(
        description="Extract event data given an event page URL"
    )
    parser.add_argument("url", help="URL to the event detail page")
    args = parser.parse_args()

    if args.url:
        url = args.url
    else:
        url = "https://visitingjogja.jogjaprov.go.id/44908/semarak-watu-gagak-10-oktober-2026/"

    response = requests.get(url)
    text = html_text.extract_text(response.text)
    client = instructor.from_provider(MODEL)
    event = client.create(
        response_model=Event,
        reasoning_effort="none",
        messages=[
            {"role": "user", "content": f"Extract data from: {text}"}
        ],
    )
    print(event)


if __name__ == "__main__":
    main()
