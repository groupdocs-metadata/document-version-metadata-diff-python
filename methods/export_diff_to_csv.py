import csv

from .compare_metadata_sets import MetadataDiff


def export_diff_to_csv(diff: MetadataDiff, output_path: str) -> None:
    """
    Serializes a MetadataDiff into a CSV audit report on disk.

    Remarks:
        Emits four columns (change_type, property, old_value, new_value). The report loads
        directly into Excel, a data-warehouse ingestion pipeline, or a SIEM without custom
        parsing. Useful for scheduled compliance snapshots.
    """
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["change_type", "property", "old_value", "new_value"])
        for k, v in diff.added.items():
            writer.writerow(["added", k, "", v])
        for k, v in diff.removed.items():
            writer.writerow(["removed", k, v, ""])
        for k, (old_v, new_v) in diff.changed.items():
            writer.writerow(["changed", k, old_v, new_v])
