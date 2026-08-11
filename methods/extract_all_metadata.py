from groupdocs.metadata import Metadata


def extract_all_metadata(document_path: str) -> dict:
    """
    Extracts every accessible metadata property from a document into a name -> value dict.

    Remarks:
        Uses GroupDocs.Metadata to open the file, walk the full property tree (built-in and
        custom), and return each property keyed by its qualified name. Foundation for diffing
        two versions of the same document during forensic or compliance audits.
    """
    result = {}
    with Metadata(document_path) as metadata:
        for prop in metadata.find_properties(lambda p: p.name is not None):
            key = prop.name
            value = str(prop.interpreted_value) if prop.interpreted_value is not None else (str(prop.value) if prop.value is not None else "")
            result[key] = value
    return result
