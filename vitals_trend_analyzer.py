"""MedLab Vitals Trend Analyzer - educational, sample data only."""
from dataclasses import dataclass

# Sample reference bands used purely to demonstrate flagging logic.
SAMPLE_BANDS = {
    "temperature_c": (36.1, 37.2),
    "pulse_bpm": (60, 100),
    "spo2_pct": (95, 100),
    "respiratory_rate": (12, 20),
}


@dataclass
class Reading:
    day: str
    temperature_c: float
    pulse_bpm: int
    spo2_pct: int
    respiratory_rate: int


def series(readings: list[Reading], field_name: str) -> list[float]:
    return [getattr(r, field_name) for r in readings]


def trend(values: list[float]) -> str:
    if len(values) < 2:
        return "not enough data"
    first_half = sum(values[:len(values) // 2]) / max(1, len(values) // 2)
    second_half = sum(values[len(values) // 2:]) / (len(values) - len(values) // 2)
    diff = second_half - first_half
    if abs(diff) < 0.05 * max(1, abs(first_half)):
        return "stable"
    return "rising" if diff > 0 else "falling"


def analyze(readings: list[Reading]) -> dict:
    report = {}
    for field_name, (low, high) in SAMPLE_BANDS.items():
        values = series(readings, field_name)
        outside = sum(1 for v in values if v < low or v > high)
        report[field_name] = {
            "average": round(sum(values) / len(values), 2),
            "min": min(values), "max": max(values),
            "trend": trend(values), "outside_sample_band": outside,
        }
    return report


def daily_flags(reading: Reading) -> list[str]:
    flags = []
    for field_name, (low, high) in SAMPLE_BANDS.items():
        value = getattr(reading, field_name)
        if value < low or value > high:
            flags.append(f"{field_name}={value} outside sample band {low}-{high}")
    return flags


def demo() -> None:
    readings = [
        Reading("Mon", 36.6, 72, 98, 16),
        Reading("Tue", 36.8, 75, 97, 16),
        Reading("Wed", 37.0, 80, 97, 18),
        Reading("Thu", 37.4, 88, 96, 19),
        Reading("Fri", 37.1, 82, 97, 17),
        Reading("Sat", 36.7, 74, 98, 15),
    ]
    print("MedLab Vitals Trend Analyzer (educational, sample data)")
    for name, stats in analyze(readings).items():
        print(f"  {name}: avg {stats['average']} range {stats['min']}-{stats['max']} "
              f"trend {stats['trend']} outside {stats['outside_sample_band']}")
    for r in readings:
        flags = daily_flags(r)
        if flags:
            print(r.day, "flags:", "; ".join(flags))


if __name__ == "__main__":
    demo()
