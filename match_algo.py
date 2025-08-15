import re
from typing import Iterable, List, Set

from data_models import MissingPerson


_WORD_RE = re.compile(r"[A-Za-z0-9']+")


def _tokenize(text: str) -> List[str]:
    if not text:
        return []
    return [t.lower() for t in _WORD_RE.findall(text.lower())]


def normalize_and_tokenize_keywords(keyword_query: str | Iterable[str]) -> List[str]:
    if isinstance(keyword_query, str):
        return _tokenize(keyword_query)
    tokens: List[str] = []
    for k in keyword_query:
        tokens.extend(_tokenize(k))
    # Deduplicate while preserving order
    seen: Set[str] = set()
    unique_tokens: List[str] = []
    for t in tokens:
        if t not in seen:
            seen.add(t)
            unique_tokens.append(t)
    return unique_tokens


def score_text_by_keywords(text: str, keywords: Iterable[str]) -> int:
    if not text:
        return 0
    text_tokens = set(_tokenize(text))
    score = 0
    for kw in keywords:
        if kw in text_tokens:
            score += 1
    return score


def score_person_by_keywords(person: MissingPerson, keywords: Iterable[str]) -> int:
    name_score = score_text_by_keywords(person.name or "", keywords)
    description_score = score_text_by_keywords(person.description or "", keywords)
    return name_score + description_score


def match_persons_by_keywords(persons: List[MissingPerson], keyword_query: str, limit: int = 100) -> List[tuple[MissingPerson, int]]:
    keywords = normalize_and_tokenize_keywords(keyword_query)
    if not keywords:
        return []
    scored = []
    for p in persons:
        s = score_person_by_keywords(p, keywords)
        if s > 0:
            scored.append((p, s))
    scored.sort(key=lambda t: t[1], reverse=True)
    return scored[:limit]