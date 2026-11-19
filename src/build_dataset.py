
from config import load_source_config

from drive_client import (
    get_drive_service,
    get_file_metadata,
    download_csv,
)

from case_note_reader import (
    get_csv_headers,
    get_csv_records,
    filter_case_notes,
    validate_source_schema,
    standardize_records,
)

from field_mappings import (
    LEGACY_FIELD_MAP,
    ENTERPRISE_FIELD_MAP,
)



def load_source(service, file_id: str) -> tuple[list[str], list[dict]]:
    """Download a CSV and return its headers and records."""
    metadata = get_file_metadata(service, file_id)
    csv_content = download_csv(service, file_id, metadata)
    headers = get_csv_headers(csv_content)
    records = get_csv_records(csv_content)
    return headers, records


def main():
    service = get_drive_service()
    config = load_source_config()
    legacy_file_id = config["legacy_file_id"]
    enterprise_file_id = config["enterprise_file_id"]

    legacy_headers, legacy_records = load_source(
        service,
        legacy_file_id
    )

    enterprise_headers, enterprise_records = load_source(
        service,
        enterprise_file_id
    )

    print("Legacy records loaded:", len(legacy_records))
    print("Enterprise records loaded:", len(enterprise_records))

    enterprise_records = filter_case_notes(enterprise_records)
    print("Enterprise Case Notes:", len(enterprise_records))

    if not enterprise_records:
        raise ValueError(
            "No Enterprise Case Note records found. "
            "Check the case_type field and filter value."
        )

    # Validate the Legacy source.
    validate_source_schema(legacy_headers, LEGACY_FIELD_MAP)
    # Validate the Enterprise source.
    validate_source_schema(enterprise_headers, ENTERPRISE_FIELD_MAP)
    print("PASS: Both source schemas validated.")

    # standardized source data
    legacy_std = standardize_records(legacy_records, LEGACY_FIELD_MAP, "legacy")
    print("Legacy standardized:", len(legacy_std))
    enterprise_std = standardize_records(enterprise_records, ENTERPRISE_FIELD_MAP, "enterprise")
    print("Enterprise standardized:", len(enterprise_std))
    # Combine dataset records
    combined = legacy_std + enterprise_std
    print("Combined records:", len(combined))

if __name__ == "__main__":
    main()

