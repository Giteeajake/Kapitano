import gettext
import os
from .build_config import LOCALEDIR

# Extract language code from LANG, e.g. 'es_ES.UTF-8' → 'es_ES'
lang = os.environ.get("LANG", "en_US").split(".")[0]

t = gettext.translation("stelaro", LOCALEDIR, languages=[lang], fallback=True)
_ = t.gettext
