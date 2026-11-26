import json
import re
from collections import Counter

def clean_tickets(tickets):
    cleaned_tickets = []
    seen_ids = set()
    for ticket in tickets:
        ticket_id = ticket.get('ticket_id')
        query = ticket.get('query')

        if ticket_id in seen_ids:
            continue

        seen_ids.add(ticket_id)
        if query is None or query.strip() == "":
            continue

        query = " ".join(query.split())
        query = re.sub(r'<.*?>', '', query)

        ticket["query"] = query
        cleaned_tickets.append(ticket)
    return cleaned_tickets


def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    tokens = text.split()
    
    stop_words = {
        "the","is", "on", "in", "and", "do", "i", "my", "to", "from", "or", "can", "how", "what", "after"
    }

    filtered_tokens = []

    for word in tokens:
        if word not in stop_words:
            filtered_tokens.append(word)
    return filtered_tokens




def analyze_tickets(cleaned_tickets):
    
    category_counts = Counter()
    word_counts = Counter()

    for ticket in cleaned_tickets:
        category = ticket["category"]
        category_counts[category] += 1


        tokens = preprocess_text(ticket["query"])
        ticket["tokens"] = tokens
        word_counts.update(tokens)

    top_keywords = word_counts.most_common(5)
    print("Category Counts:")
    print(dict(category_counts))
    print("\nTop  5Keywords:")
    print(top_keywords)
    with open("data/cleaned_tickets.json", "w") as file:
        json.dump(cleaned_tickets, file, indent=4)


def main():
    with open("data/support_tickets.json", "r") as file:
        tickets = json.load(file)
    cleaned_tickets = clean_tickets(tickets)
    analyze_tickets(cleaned_tickets)
main()