from groupdocs.metadata import Metadata
from groupdocs.metadata.tagging import Tags


def detect_revision_history(path_v1: str, path_v2: str) -> dict:
    """
    Detects revision-related metadata changes such as RevisionNumber, TotalEditingTime, and LastPrinted.

    Remarks:
        Uses GroupDocs.Metadata tag predicates to isolate time and revision properties, then
        reports the numeric or timestamp delta between the two versions. Exposes editing
        activity invisible to end users and is the primary signal for document forensics.
    """
    v1 = _read_revision(path_v1)
    v2 = _read_revision(path_v2)
    all_keys = set(v1.keys()) | set(v2.keys())
    changes = {}
    for k in all_keys:
        old_v = v1.get(k, "<missing>")
        new_v = v2.get(k, "<missing>")
        if old_v != new_v:
            changes[k] = (old_v, new_v)
    return changes


def _read_revision(path: str) -> dict:
    result = {}
    with Metadata(path) as metadata:
        props = metadata.find_properties(lambda p:
            Tags.time.modified in list(p.tags)
            or Tags.time.created in list(p.tags)
            or Tags.time.printed in list(p.tags)
            or (p.name is not None and ("Revision" in p.name or "EditTime" in p.name or "EditingTime" in p.name)))
        for prop in props:
            value = str(prop.interpreted_value) if prop.interpreted_value is not None else (str(prop.value) if prop.value is not None else "")
            result[prop.name] = value
    return result
