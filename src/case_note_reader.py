import csv
import io

def get_csv_headers(csv_content: str) -> list[str]:
    head = io.StringIO(csv_content)
    reader = csv.DictReader(head)
    headers = reader.fieldnames
    return headers if headers is not None else []


def get_csv_records(csv_content: str) -> list[dict]:
    row = io.StringIO(csv_content)
    reader = csv.DictReader(row)
    records = list(reader)
    return records

def filter_case_notes(records: list[dict]) -> list[dict]:
    """Return only Enterprise Case Note records."""
    case_notes = []
    for record in records:
        if record.get("case_type") == "Case_Note":
            case_notes.append(record)
    return case_notes

def get_populated_columns(
    records: list[dict],
    headers: list[str]
) -> list[str]:
    """Return columns containing at least one nonempty value."""
    populated_columns = []
    for column in headers:
        has_data = any(
            record.get(column) is not None
            and str(record.get(column)).strip() != ""
            for record in records
        )
        if has_data:
            populated_columns.append(column)
    return populated_columns

def standardize_record(record: dict, field_map: dict) -> dict:
    std_rec = {}
    for std_name, src_name in field_map.items(): #items() returns the map dict key-value pairs
        value = record.get(src_name) #assigns row level values
        std_rec[std_name] = value #add row level values to the new dict by related it to the old source field name
    return std_rec


def standardize_records(records: list[dict], field_map: dict, source_system: str) -> list[dict]:
    standardized = []
    for record in records:
        std_rec = standardize_record(record, field_map)
        std_rec["source_system"] = source_system
        standardized.append(std_rec)
    return standardized

def validate_source_schema(headers: list[str], field_map: dict):
    # 1. Convert the expected source columns into a set.
    field_maps = set(field_map.values())
    # 2. Convert the actual CSV headers into a set.
    headers = set(headers)
    # 3. Calculate which expected columns are missing.
    missing = field_maps - headers
    # 4. If any are missing, raise a ValueError.
    if missing:
        raise ValueError(f"Missing Required Columns: {sorted(missing)}")


if __name__ == "__main__":

    # -----------------------------------
    # TEST 1: CSV Reading
    # -----------------------------------
    sample_csv = """case_id,participant_id,note
1001,P001,Discussed employment opportunities
1002,P002,Participant unavailable
1003,P003,Followed up on housing application"""

    headers = get_csv_headers(sample_csv)
    records = get_csv_records(sample_csv)

    assert headers == ["case_id", "participant_id", "note"]
    assert len(records) == 3
    assert records[0]["case_id"] == "1001"
    assert records[1]["note"] == "Participant unavailable"

    print("PASS: CSV reading")


    # -----------------------------------
    # TEST 2: Record Standardization
    # -----------------------------------
    test_records = [
        {
            "Case ID": "1001",
            "Case Note": "Discussed employment"
        },
        {
            "Case ID": "1002",
            "Case Note": "Participant unavailable"
        }
    ]

    test_map = {
        "record_id": "Case ID",
        "note_text": "Case Note"
    }

    result = standardize_records(
        test_records,
        test_map,
        "legacy"
    )

    assert len(result) == 2
    assert result[0]["record_id"] == "1001"
    assert result[0]["source_system"] == "legacy"
    assert result[1]["note_text"] == "Participant unavailable"

    print("PASS: Record standardization")


    # -----------------------------------
    # TEST 3: Schema Validation
    # -----------------------------------
    valid_headers = ["Case ID", "Case Note"]
    invalid_headers = ["Case ID"]

    # Test a valid schema.
    validate_source_schema(valid_headers, test_map)

    print("PASS: Valid schema accepted")

    # Test an invalid schema.
    try:
        validate_source_schema(invalid_headers, test_map)
    except ValueError as error:
        assert "Case Note" in str(error)
        print("PASS: Missing source column detected")
    else:
        raise AssertionError(
            "Schema validation failed to detect missing column."
        )

    print("All tests passed.")

