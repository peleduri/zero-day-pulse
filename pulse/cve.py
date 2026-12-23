"""The one definition of a CVE id, shared by every module that parses them."""
import re
from typing import List, Optional

# At most 19 digits, as in the CVE record schema. The lookahead rejects a longer
# number instead of cutting it to 19 digits.
CVE_PATTERN = r"CVE-[0-9]{4}-[0-9]{4,19}(?![0-9])"
CVE_RE = re.compile(CVE_PATTERN, re.IGNORECASE)


def norm_cve(value) -> Optional[str]:
    """``value`` as an upper-case CVE id, or ``None`` if it is not exactly one."""
    s = str(value or "").strip().upper()
    return s if CVE_RE.fullmatch(s) else None


def valid_cves(values) -> List[str]:
    """The valid ids in ``values``, normalized and without duplicates, in order."""
    return list(dict.fromkeys(c for c in map(norm_cve, values or []) if c))
