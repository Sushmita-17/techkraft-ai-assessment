
import requests
import logging


logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def fetch_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    logging.info("fetching api request")

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        posts = response.json()
        posts = posts[:5]

        documents = []

        for post in posts:
            document = {
                "doc_id": post["id"],
                "title": post["title"].strip(),
                "content": post["body"].replace("\n", " ").strip(),
                "word_count": len(post["body"].split())
            }
            documents.append(document)

        logging.info("api request successful")
        return documents

    except requests.exceptions.Timeout:
        logging.error("Request timed out")
    except requests.exceptions.ConnectionError:
        logging.error("Connection error occurred")
    except requests.exceptions.HTTPError as err:
        logging.error("HTTP error occurred: %s", err)

    logging.warning("using fallback documents")

    return [
        {
            "doc_id": 101,
            "title": "VPN Password Reset",
            "content": "Contact the IT department for help resetting your VPN password.",
            "word_count": 11
        },
        {
            "doc_id": 102,
            "title": "Remote Work Policy",
            "content": "Employees should follow the company remote work policy.",
            "word_count": 9
        }
    ]


def main():
    documents = fetch_posts()

    for document in documents:
        print(document)
main()
