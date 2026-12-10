"""JSON-backed persistent calculation history."""
import json
from datetime import datetime
from pathlib import Path
class HistoryManager:
    def __init__(self, path):
        self.path = Path(path); self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists(): self._write([])
    def _read(self):
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            return data if isinstance(data, list) else []
        except (OSError, json.JSONDecodeError): return []
    def _write(self, data): self.path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    def all(self): return list(reversed(self._read()))
    def add(self, expression, result):
        data = self._read()
        data.append({"id": datetime.now().timestamp(), "time": datetime.now().isoformat(timespec="seconds"),
                     "expression": str(expression), "result": str(result)})
        self._write(data[-2000:])
    def delete(self, entry_id):
        self._write([x for x in self._read() if x["id"] != entry_id])
    def clear(self): self._write([])
    def search(self, query):
        q = query.lower()
        return [x for x in self.all() if q in x["expression"].lower() or q in x["result"].lower()]
    def export(self, destination):
        Path(destination).write_text(json.dumps(self.all(), indent=2), encoding="utf-8")
