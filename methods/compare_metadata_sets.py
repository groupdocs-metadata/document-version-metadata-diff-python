from .extract_all_metadata import extract_all_metadata


class MetadataDiff:
    def __init__(self):
        self.added = {}
        self.removed = {}
        self.changed = {}

    @property
    def total_changes(self) -> int:
        return len(self.added) + len(self.removed) + len(self.changed)


def compare_metadata_sets(path_v1: str, path_v2: str) -> MetadataDiff:
    """
    Compares metadata between two document versions and returns a structured diff.

    Remarks:
        Uses GroupDocs.Metadata to load both files, extract every property, and report added,
        removed, and changed values. Useful for legal e-discovery, forensic audits, and
        detecting unauthorized document ownership changes across revisions.
    """
    v1 = extract_all_metadata(path_v1)
    v2 = extract_all_metadata(path_v2)
    diff = MetadataDiff()

    for k, v in v2.items():
        if k not in v1:
            diff.added[k] = v
        elif v1[k] != v:
            diff.changed[k] = (v1[k], v)

    for k, v in v1.items():
        if k not in v2:
            diff.removed[k] = v

    return diff
