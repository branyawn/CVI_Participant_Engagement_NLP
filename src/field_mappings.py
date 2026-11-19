
LEGACY_FIELD_MAP = {
    "record_id": "formid",
    "participant_id": "form.participantID",
    "contact_date": "form.date_of_contact__attempted_contact",
    "program_site": "form.name_of_program_site",
    "worker_id": "username",
    "contact_type": "form.type_of_contact",
    "contact_focus": "form.focus_of_contact",
    "note_text": "form.additional_notes",
}

ENTERPRISE_FIELD_MAP = {
    "record_id": "case_id_raw",
    "participant_id": "properties_Participant_ID",
    "contact_date": "properties_Date_of_Case_Note",
    "program_site": "properties_Program_Site_Name",
    "worker_id": "properties_Username",
    "contact_type": "properties_Type_of_contact",
    "contact_focus": "properties_Focus_of_contact",
    "note_text": "properties_Case_Notes",
}
