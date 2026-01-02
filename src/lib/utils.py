"""
Utility functions for the todo application.
"""
from typing import List, Dict, Any, Optional
import re
from datetime import datetime


def priority_to_int(priority: str) -> int:
    """
    Convert priority string to integer for comparison.
    High = 0, Medium = 1, Low = 2 (for ascending sort)

    Args:
        priority: Priority level ("high", "medium", "low")

    Returns:
        Integer representation for comparison
    """
    priority_map = {
        "high": 0,
        "medium": 1,
        "low": 2
    }
    return priority_map.get(priority, 1)  # Default to medium if invalid


def compare_priorities(priority1: str, priority2: str) -> int:
    """
    Compare two priorities.

    Args:
        priority1: First priority to compare
        priority2: Second priority to compare

    Returns:
        -1 if priority1 is higher, 0 if equal, 1 if priority2 is higher
    """
    int1 = priority_to_int(priority1)
    int2 = priority_to_int(priority2)

    if int1 < int2:
        return -1
    elif int1 > int2:
        return 1
    else:
        return 0


def normalize_tags(tags: List[str]) -> List[str]:
    """
    Normalize tags by removing duplicates and stripping whitespace.

    Args:
        tags: List of tags to normalize

    Returns:
        Normalized list of tags without duplicates
    """
    normalized = []
    seen = set()

    for tag in tags:
        if isinstance(tag, str):
            clean_tag = tag.strip().lower()
            if clean_tag and clean_tag not in seen:
                normalized.append(clean_tag)
                seen.add(clean_tag)

    return normalized


def validate_date_format(date_str: str) -> bool:
    """
    Validate that the date string is in YYYY-MM-DD format and is a valid date.

    Args:
        date_str: Date string to validate

    Returns:
        True if valid, False otherwise
    """
    if not date_str:
        return True  # Allow None/empty as valid

    import re
    pattern = r"^\d{4}-\d{2}-\d{2}$"
    if not re.match(pattern, date_str):
        return False

    try:
        # Validate that it's actually a valid date
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def parse_date(date_str: str) -> Optional[datetime]:
    """
    Parse a date string into a datetime object.

    Args:
        date_str: Date string in YYYY-MM-DD format

    Returns:
        Datetime object or None if invalid
    """
    if not date_str:
        return None

    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        return None


def keyword_search(text: str, keywords: List[str], case_sensitive: bool = False) -> bool:
    """
    Check if any of the keywords are found in the text.

    Args:
        text: Text to search in
        keywords: List of keywords to search for
        case_sensitive: Whether the search should be case sensitive

    Returns:
        True if any keyword is found, False otherwise
    """
    if not text or not keywords:
        return False

    search_text = text if case_sensitive else text.lower()
    if not case_sensitive:
        keywords = [kw.lower() for kw in keywords]

    for keyword in keywords:
        if keyword in search_text:
            return True

    return False


def parse_filter_params(filter_str: str) -> Dict[str, Any]:
    """
    Parse filter parameters from a filter string.

    Args:
        filter_str: Filter string in format "key:value,key:value"

    Returns:
        Dictionary of filter parameters
    """
    filters = {}

    if not filter_str:
        return filters

    try:
        pairs = filter_str.split(',')
        for pair in pairs:
            if ':' in pair:
                key, value = pair.split(':', 1)
                key = key.strip().lower()
                value = value.strip()

                # Handle special cases for different filter types
                if key == 'priority':
                    if value in ['high', 'medium', 'low']:
                        filters['priority'] = value
                    else:
                        # Handle multiple priorities
                        priorities = [p.strip() for p in value.split('|')]
                        valid_priorities = [p for p in priorities if p in ['high', 'medium', 'low']]
                        if valid_priorities:
                            filters['priority'] = valid_priorities
                elif key == 'status':
                    if value in ['completed', 'incomplete']:
                        filters['status'] = value
                elif key == 'due_date':
                    if validate_date_format(value):
                        filters['due_date'] = value
                else:
                    filters[key] = value
    except Exception:
        # If parsing fails, return empty filters
        pass

    return filters