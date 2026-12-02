import csv
import statistics
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "private" / "combined_case_notes.csv"


def load_dataset(path: Path) -> list[dict]:
    """Load the combined Case Note dataset."""
    with path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        records = list(reader)
    return records


def count_missing_notes(records: list[dict]) -> int:
    """Count Case Notes with missing or blank narrative text."""
    missing = 0
    for record in records:
        text = record.get("note_text") or ""
        clean_text = text.strip()
        if not clean_text:
            missing += 1
    return missing


def count_missing_participant_ids(records: list[dict]) -> int:
    """Count records with missing or blank participant IDs."""
    missing = 0
    for record in records:
        participant = record.get("participant_id") or ""
        clean_id = participant.strip()
        if not clean_id:
            missing += 1
    return missing


def count_duplicate_record_ids(records: list[dict]) -> int:
    """Count records with repeated IDs within the same source system."""
    seen = set()
    duplicates = 0
    for record in records:
        record_id = record.get("record_id") or ""
        if not record_id.strip():
            continue
        source = record.get("source_system") or ""
        grain_id = (record_id, source)
        if grain_id in seen:
            duplicates += 1
        else:
            seen.add(grain_id)
    return duplicates

def get_note_word_counts(records: list[dict]) -> list[int]:
    """Return word counts for nonempty Case Note narratives."""
    word_counts = []
    for record in records:
        note = record.get("note_text") or ""
        clean_note = note.strip()
        if not clean_note:
            continue
        words = clean_note.split()
        word_counts.append(len(words))
    return word_counts

def summarize_word_counts(word_counts: list[int]) -> dict:
    """Calculate descriptive statistics for narrative lengths."""
    if not word_counts:
        raise ValueError("No word counts available.")
    summary = {
        "count": len(word_counts),
        "minimum": min(word_counts),
        "maximum": max(word_counts),
        "mean": round(statistics.mean(word_counts), 2),
        "median": statistics.median(word_counts),
    }
    return summary

def main():
    records = load_dataset(DATA_PATH)
    print("Total records:", len(records))

    missing_notes = count_missing_notes(records)
    print("Missing narratives:", missing_notes)

    missing_participants = count_missing_participant_ids(records)
    print("Missing participant IDs:", missing_participants)

    duplicate_case_notes = count_duplicate_record_ids(records)
    print("Number of Duplicates:", duplicate_case_notes)

    # Separate records by source system.
    legacy_records = [
        record for record in records
        if record.get("source_system") == "legacy"
    ]

    enterprise_records = [
        record for record in records
        if record.get("source_system") == "enterprise"
    ]

    # Calculate word counts for each source.
    legacy_counts = get_note_word_counts(legacy_records)
    enterprise_counts = get_note_word_counts(enterprise_records)
    combined_counts = get_note_word_counts(records)
    # Generate statistical summaries.
    legacy_summary = summarize_word_counts(legacy_counts)
    enterprise_summary = summarize_word_counts(enterprise_counts)
    combined_summary = summarize_word_counts(combined_counts)

    # Display aggregate results.
    print("Legacy:", legacy_summary)
    print("Enterprise:", enterprise_summary)
    print("Combined:", combined_summary)


if __name__ == "__main__":
    main()