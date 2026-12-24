import requests
from minsearch import Index

def load_faq_data() -> list[str] | None:
    """Fetch the FAQ data and return it as a list of documents"""
    docs_url = "https://datatalks.club/faq/json/courses.json"

    responses = requests.get(docs_url)
    courses_raw = responses.json()
    documents = []
    url_prefix = "https://datatalks.club/faq"

    for course in courses_raw:
        course_url= f"{url_prefix}{course["path"]}"

        course_response = requests.get(course_url)
        course_response.raise_for_status()

        course_data = course_response.json()
        documents.extend(course_data)

        return documents

def build_index(documents):
    """Accepts the documents and builds a searchable index"""
    index = Index(
        text_fields=["question", "section", "answer"],
        keyword_fields=["course"]
    )

    index.fit(documents)

    return index
