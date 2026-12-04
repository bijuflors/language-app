import json
import re
from pathlib import Path

from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/lessons", tags=["lessons"])

CONTENT_DIR = Path(__file__).resolve().parents[2] / "content"
SAFE_NAME = re.compile(r"[a-z0-9-]+")


@router.get("/{course}/{slug}")
def get_lesson(course: str, slug: str):
    if not (SAFE_NAME.fullmatch(course) and SAFE_NAME.fullmatch(slug)):
        raise HTTPException(status_code=404, detail="درس پیدا نشد")

    path = CONTENT_DIR / course / f"{slug}.json"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="این درس هنوز ساخته نشده")

    return json.loads(path.read_text(encoding="utf-8"))