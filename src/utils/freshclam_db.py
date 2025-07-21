from typing import List, Tuple


def database_custom_urls(*urls: str) -> List[Tuple[str, str]]:
    return [("DatabaseCustomURL", url) for url in urls]
