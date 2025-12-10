from typing import Any, Dict

def paginate(sequence, page: int = 1, per_page: int = 20) -> Dict[str, Any]:
    total = len(sequence)
    start = (page - 1) * per_page
    end = start + per_page
    data = sequence[start:end]
    return {"total": total, "page": page, "per_page": per_page, "items": data}
