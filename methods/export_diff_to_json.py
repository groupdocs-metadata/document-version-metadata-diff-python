import json

from .compare_metadata_sets import MetadataDiff


def export_diff_to_json(diff: MetadataDiff, output_path: str) -> None:
    """
    Serializes a MetadataDiff into a human-readable JSON audit report on disk.

    Remarks:
        Emits a stable schema with three top-level maps (added, removed, changed). The report
        can be diffed across audits, fed to a compliance dashboard, or attached to a
        legal-discovery export without further transformation.
    """
    payload = {
        "added": diff.added,
        "removed": diff.removed,
        "changed": {k: {"from": v[0], "to": v[1]} for k, v in diff.changed.items()},
    }
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
