from groupdocs.metadata import Metadata
from groupdocs.metadata.tagging import Tags


def detect_ownership_changes(path_v1: str, path_v2: str) -> dict:
    """
    Detects changes in document ownership and authorship between two versions.

    Remarks:
        Uses GroupDocs.Metadata tag predicates to surface only identity-bearing properties
        (Creator, Editor, Manager, Company) and reports how each one changed. The core signal
        used by legal-discovery teams to prove or refute document tampering claims.
    """
    v1 = _read_ownership(path_v1)
    v2 = _read_ownership(path_v2)
    all_keys = set(v1.keys()) | set(v2.keys())
    changes = {}
    for k in all_keys:
        old_v = v1.get(k, "<missing>")
        new_v = v2.get(k, "<missing>")
        if old_v != new_v:
            changes[k] = (old_v, new_v)
    return changes


def _read_ownership(path: str) -> dict:
    result = {}
    with Metadata(path) as metadata:
        props = metadata.find_properties(lambda p:
            Tags.person.creator in list(p.tags)
            or Tags.person.editor in list(p.tags)
            or Tags.person.manager in list(p.tags)
            or Tags.corporate.company in list(p.tags))
        for prop in props:
            value = str(prop.interpreted_value) if prop.interpreted_value is not None else (str(prop.value) if prop.value is not None else "")
            result[prop.name] = value
    return result
