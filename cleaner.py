import time
from dataclasses import dataclass, field
from googleapiclient.discovery import Resource
from categories import Category


MAX_RESULTS_PER_PAGE = 500
BATCH_TRASH_SIZE = 1000  # Gmail batchModify accepts up to 1000 ids


@dataclass
class CategoryResult:
    category: Category
    count: int
    message_ids: list[str] = field(default_factory=list)


def _fetch_message_ids(service: Resource, query: str) -> list[str]:
    """Return all message IDs matching a Gmail search query."""
    ids: list[str] = []
    page_token = None

    while True:
        params: dict = {
            "userId": "me",
            "q": query,
            "maxResults": MAX_RESULTS_PER_PAGE,
            "fields": "messages/id,nextPageToken",
        }
        if page_token:
            params["pageToken"] = page_token

        response = service.users().messages().list(**params).execute()
        messages = response.get("messages", [])
        ids.extend(m["id"] for m in messages)

        page_token = response.get("nextPageToken")
        if not page_token:
            break

    return ids


def scan_categories(service: Resource, categories: list[Category]) -> list[CategoryResult]:
    """Count emails per category without modifying anything."""
    results: list[CategoryResult] = []

    for cat in categories:
        ids = _fetch_message_ids(service, cat.query)
        results.append(CategoryResult(category=cat, count=len(ids), message_ids=ids))

    return results


def trash_messages(service: Resource, message_ids: list[str]) -> int:
    """Move messages to trash in batches. Returns count trashed."""
    if not message_ids:
        return 0

    trashed = 0
    for i in range(0, len(message_ids), BATCH_TRASH_SIZE):
        chunk = message_ids[i : i + BATCH_TRASH_SIZE]
        service.users().messages().batchModify(
            userId="me",
            body={
                "ids": chunk,
                "addLabelIds": ["TRASH"],
                "removeLabelIds": ["INBOX"],
            },
        ).execute()
        trashed += len(chunk)
        if i + BATCH_TRASH_SIZE < len(message_ids):
            time.sleep(0.5)  # stay under Gmail API rate limits

    return trashed
