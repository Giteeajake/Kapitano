from typing import Dict, List, Tuple

from .paths_config import CLAMAV_DATABASE_DIR
from .freshclam_db import database_custom_urls

"""
IMPORTANT:
- 'clamscan' keys must be boolean and exactly correspond to
  valid clamscan CLI flags (underscores replaced by hyphens).
"""
DEFAULT_PREFERENCES: Dict[str, Dict[str, str]] = {
    "clamscan": {
        "recursive": "false",
        "detect_pua": "false",
        "detect_structured": "false",
        "heuristic_alerts": "false",
    },
    "logbook": {"delete_on_exit": "false"},
    "update": {"auto_update_on_start": "false"},
    "freshclam": {
        "use_ditekshen": "false",
        "use_interserver": "false",
        "use_linux_malware_detect": "false",
        "use_sanesecurity": "false",
        "use_bofhland": "false",
        "use_foxhole": "false",
        "use_porcupine": "false",
        "use_winnow": "false",
        "use_securiteinfo": "false",
        "use_twinclams": "false",
        "use_urlhaus": "false",
    },
}

DEFAULT_FRESHCLAM_CONFIG: List[Tuple[str, str]] = [
    ("DatabaseMirror", "database.clamav.net"),
    ("DatabaseDirectory", CLAMAV_DATABASE_DIR),
]

FRESHCLAM_DATABASE_DITEKSHEN = database_custom_urls(
    "https://raw.githubusercontent.com/ditekshen/detection/master/clamav/clamav.ldb",
    "https://raw.githubusercontent.com/ditekshen/detection/master/clamav/indicator_rmm.ldb",
)

FRESHCLAM_DATABASE_INTERSERVER = database_custom_urls(
    "http://sigs.interserver.net/interserver256.hdb",
    "http://sigs.interserver.net/shell.ldb",
    "http://sigs.interserver.net/interservertopline.db",
    "http://sigs.interserver.net/whitelist.fp",
)

FRESHCLAM_DATABASE_LINUX_MALWARE_DETECT = database_custom_urls(
    "https://cdn.rfxn.com/downloads/rfxn.hdb",
    "https://cdn.rfxn.com/downloads/rfxn.ndb",
    "https://cdn.rfxn.com/downloads/rfxn.yara",
)

FRESHCLAM_DATABASE_SANESECURITY = database_custom_urls(
    "http://mirror.seichter.de/sanesecurity/badmacro.ndb",
    "http://mirror.seichter.de/sanesecurity/blurl.ndb",
    "http://mirror.seichter.de/sanesecurity/hackingteam.hsb",
    "http://mirror.seichter.de/sanesecurity/junk.ndb",
    "http://mirror.seichter.de/sanesecurity/jurlbl.ndb",
    "http://mirror.seichter.de/sanesecurity/jurlbla.ndb",
    "http://mirror.seichter.de/sanesecurity/lott.ndb",
    "http://mirror.seichter.de/sanesecurity/malwarehash.hsb",
    "http://mirror.seichter.de/sanesecurity/MiscreantPunch099-INFO-Low.ldb",
    "http://mirror.seichter.de/sanesecurity/MiscreantPunch099-Low.ldb",
    "http://mirror.seichter.de/sanesecurity/phish.ndb",
    "http://mirror.seichter.de/sanesecurity/rogue.hdb",
    "http://mirror.seichter.de/sanesecurity/sanesecurity.ftm",
    "http://mirror.seichter.de/sanesecurity/Sanesecurity_BlackEnergy.yara",
    "http://mirror.seichter.de/sanesecurity/Sanesecurity_sigtest.yara",
    "http://mirror.seichter.de/sanesecurity/Sanesecurity_spam.yara",
    "http://mirror.seichter.de/sanesecurity/scam.ndb",
    "http://mirror.seichter.de/sanesecurity/shelter.ldb",
    "http://mirror.seichter.de/sanesecurity/sigwhitelist.ign2",
    "http://mirror.seichter.de/sanesecurity/spam.ldb",
    "http://mirror.seichter.de/sanesecurity/spamattach.hdb",
    "http://mirror.seichter.de/sanesecurity/spamimg.hdb",
    "http://mirror.seichter.de/sanesecurity/spear.ndb",
    "http://mirror.seichter.de/sanesecurity/spearl.ndb",
)

FRESHCLAM_DATABASE_BOFHLAND = database_custom_urls(
    "http://mirror.seichter.de/sanesecurity/bofhland_cracked_URL.ndb",
    "http://mirror.seichter.de/sanesecurity/bofhland_malware_attach.hdb",
    "http://mirror.seichter.de/sanesecurity/bofhland_malware_URL.ndb",
    "http://mirror.seichter.de/sanesecurity/bofhland_phishing_URL.ndb",
)

FRESHCLAM_DATABASE_FOXHOLE = database_custom_urls(
    "http://mirror.seichter.de/sanesecurity/foxhole_filename.cdb",
    "http://mirror.seichter.de/sanesecurity/foxhole_generic.cdb",
    "http://mirror.seichter.de/sanesecurity/foxhole_js.cdb",
    "http://mirror.seichter.de/sanesecurity/foxhole_js.ndb",
)

FRESHCLAM_DATABASE_FOXHOLE_EXTENDED = database_custom_urls(
    "http://mirror.seichter.de/sanesecurity/foxhole_all.cdb",
    "http://mirror.seichter.de/sanesecurity/foxhole_all.ndb",
    "http://mirror.seichter.de/sanesecurity/foxhole_mail.cdb",
)

FRESHCLAM_DATABASE_PORCUPINE = database_custom_urls(
    "http://mirror.seichter.de/sanesecurity/porcupine.ndb",
    "http://mirror.seichter.de/sanesecurity/porcupine.hsb",
)

FRESHCLAM_DATABASE_WINNOW = database_custom_urls(
    "http://mirror.seichter.de/sanesecurity/winnow.attachments.hdb",
    "http://mirror.seichter.de/sanesecurity/winnow_bad_cw.hdb",
    "http://mirror.seichter.de/sanesecurity/winnow.complex.patterns.ldb",
    "http://mirror.seichter.de/sanesecurity/winnow_extended_malware.hdb",
    "http://mirror.seichter.de/sanesecurity/winnow_extended_malware_links.ndb",
    "http://mirror.seichter.de/sanesecurity/winnow_malware.hdb",
    "http://mirror.seichter.de/sanesecurity/winnow_malware_links.ndb",
    "http://mirror.seichter.de/sanesecurity/winnow_phish_complete_url.ndb",
    "http://mirror.seichter.de/sanesecurity/winnow_spam_complete.ndb",
)

FRESHCLAM_DATABASE_SECURITEINFO = []  # Requires user account

FRESHCLAM_DATABASE_TWINCLAMS = database_custom_urls(
    "https://raw.githubusercontent.com/splunk/twinclams/master/twinclams.ldb",
)

FRESHCLAM_DATABASE_URLHAUS = database_custom_urls(
    "https://urlhaus.abuse.ch/downloads/urlhaus.ndb",
)

FRESHCLAM_DATABASE_MAP: Dict[str, List[Tuple[str, str]]] = {
    "use_ditekshen": FRESHCLAM_DATABASE_DITEKSHEN,
    "use_interserver": FRESHCLAM_DATABASE_INTERSERVER,
    "use_linux_malware_detect": FRESHCLAM_DATABASE_LINUX_MALWARE_DETECT,
    "use_sanesecurity": FRESHCLAM_DATABASE_SANESECURITY,
    "use_bofhland": FRESHCLAM_DATABASE_BOFHLAND,
    "use_foxhole": FRESHCLAM_DATABASE_FOXHOLE,
    "use_foxhole_extended": FRESHCLAM_DATABASE_FOXHOLE_EXTENDED,
    "use_porcupine": FRESHCLAM_DATABASE_PORCUPINE,
    "use_winnow": FRESHCLAM_DATABASE_WINNOW,
    "use_securiteinfo": FRESHCLAM_DATABASE_SECURITEINFO,
    "use_twinclams": FRESHCLAM_DATABASE_TWINCLAMS,
    "use_urlhaus": FRESHCLAM_DATABASE_URLHAUS,
}
