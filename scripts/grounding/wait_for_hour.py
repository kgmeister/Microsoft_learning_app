#!/usr/bin/env python3
"""WebFetch's limit is per clock hour and shared. GO unless someone recorded that this hour is used up.

    python wait_for_hour.py --hit   the limit was just reported: record it, then wait
    python wait_for_hour.py         wait if this hour is used up (at most 9.5 minutes; run again until GO)"""
import sys, time
from pathlib import Path
F = Path(__file__).resolve().parents[2] / "work" / "limit_hit_hour"
hour = lambda: int(time.time() // 3600)
if "--hit" in sys.argv: F.write_text(str(hour()))
end = time.time() + 570
while (F.exists() and F.read_text().strip() == str(hour())) or time.time() % 3600 < 20:
    if time.time() > end:
        print(f"WAIT: {60 - int(time.time() % 3600 // 60)} minutes left in this hour. Run it again."); sys.exit()
    time.sleep(5)
print("GO")
