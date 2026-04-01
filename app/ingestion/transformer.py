# ingestion/transformer.py

def transform_ticket(ticket):
    docs = []

    base_meta = {
        "ticket_id": ticket["ticket_id"],
        "category": ticket["category"],
        "status": ticket["status"],
        "is_validated": True
    }

    docs.append({
        "id": f"{ticket['ticket_id']}_problem",
        "text": ticket["description"],
        "metadata": {**base_meta, "type": "problem"}
    })

    docs.append({
        "id": f"{ticket['ticket_id']}_resolution",
        "text": " ".join(ticket["resolution_steps"]),
        "metadata": {**base_meta, "type": "resolution"}
    })

    return docs