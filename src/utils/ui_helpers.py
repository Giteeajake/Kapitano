from .i18n import _


def get_logbook_structure(entry):
    structure = []

    # Hostiles page only if hostile_list exists and is not empty
    if entry.get("hostile_list"):
        hostiles_rows = [
            {"title": hostile["signature"], "subtitle": hostile["file"]}
            for hostile in entry["hostile_list"]
        ]

        structure.append(
            {
                "title": _("Hostiles"),
                "icon": "face-devilish-symbolic",
                "groups": [{"rows": hostiles_rows}],
            }
        )

    # Report page always present
    engine_parts = []
    for key in ["engine", "db_version", "db_date"]:
        value = entry.get(key)
        if value:
            engine_parts.append(str(value))
    engine_info = "\n".join(engine_parts) if engine_parts else _("Unknown")

    structure.append(
        {
            "title": _("Report"),
            "icon": "x-office-presentation-symbolic",
            "groups": [
                {
                    "rows": [
                        {
                            "title": _("Date"),
                            "subtitle": entry["timestamp"],
                        },
                        {
                            "title": _("Hostiles Detected"),
                            "subtitle": str(entry["hostile_count"]),
                        },
                        {
                            "title": _("Duration"),
                            "subtitle": entry.get("duration") or _("Unknown"),
                        },
                        {
                            "title": _("Engine"),
                            "subtitle": engine_info,
                        },
                    ],
                }
            ],
        }
    )

    return structure
