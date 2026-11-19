
from drive_client import (
    get_drive_service,
    get_file_metadata,
    download_csv,
)

from case_note_reader import (
    get_csv_headers,
    get_csv_records,
    filter_case_notes,
    get_populated_columns,
)

from config import load_source_config


def inventory_dataset(
    service,
    file_id: str,
    source_name: str
):
    """Inspect fields in Legacy or Enterprise Case Note data."""

    metadata = get_file_metadata(service, file_id)
    csv_content = download_csv(service, file_id, metadata)

    headers = get_csv_headers(csv_content)
    records = get_csv_records(csv_content)

    print(f"\n--- {source_name} ---")
    print("Original records:", len(records))
    print("Original columns:", len(headers))

    # Enterprise contains multiple case types.
    if source_name == "ENTERPRISE":
        records = filter_case_notes(records)

        if not records:
            raise ValueError(
                "No Enterprise Case Note records found. "
                "Verify the case_type field and filter value."
            )

    print("Case Note records:", len(records))

    headers = get_populated_columns(records, headers)

    print("Populated columns:", len(headers))
    print("Retained column names:")

    for column in headers:
        print(f"  - {column}")

    return headers, records


def main():
    service = get_drive_service()

    # Read file IDs from the private configuration.
    config = load_source_config()

    legacy_file_id = config["legacy_file_id"]
    enterprise_file_id = config["enterprise_file_id"]

    legacy_headers, legacy_records = inventory_dataset(
        service,
        legacy_file_id,
        "LEGACY"
    )

    enterprise_headers, enterprise_records = inventory_dataset(
        service,
        enterprise_file_id,
        "ENTERPRISE"
    )


if __name__ == "__main__":
    main()
