"""Static contract check for the legacy Groovy handler. Run with python3."""
from pathlib import Path
import re

handler = Path(__file__).resolve().parents[1] / "devicetypes/mitchpond/quirky-wink-tripper.src/quirky-wink-tripper.groovy"
source = handler.read_text()
curve = dict((int(k), int(v)) for k, v in re.findall(
    r"(\d+):(\d+)", source.split("def batteryMap = [")[1].split("]")[0]))
lo, hi = [int(re.search(r"def " + key + r"Volts = (\d+)", source)[1])
          for key in ("min", "max")]
assert [curve[min(hi, max(lo, v))] for v in range(20, 31)] == [
    0, 0, 10, 20, 25, 50, 75, 100, 100, 100, 100]
assert "rawValue" not in source
assert 'equalsIgnoreCase("FF")' in source and 'voltage != 0xFF' in source
