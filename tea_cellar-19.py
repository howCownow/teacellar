# === Stage 19: Аномальные значения ===
# Project: TeaCellar
import statistics


class OutlierDetector:
    """Выявляет аномальные (продуцированные) значения числового поля чая."""

    def __init__(self):
        self._values = []

    def feed(self, values):
        self._values = list(values)

    def detect(self, field_name):
        if not self._values:
            return []
        if len(self._values) < 4:
            return []
        q1 = statistics.quantiles(self._values, n=4)[1]
        q3 = statistics.quantiles(self._values, n=4)[2]
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        return [v for v in self._values if v < lower or v > upper]


def detect_outliers(tea_records, field_name="grams_left"):
    """Простой статистический способ найти аномалии в числовом поле коллекции."""
    values = [record.get(field_name) for record in tea_records if isinstance(record.get(field_name), (int, float))]
    detector = OutlierDetector()
    detector.feed(values)
    return detector.detect(field_name)


if __name__ == "__main__":
    sample = [
        {"name": "Assam", "grams_left": 500},
        {"name": "Sencha", "grams_left": 320},
        {"name": "Gunpowder", "grams_left": 280},
        {"name": "Darjeeling", "grams_left": 410},
        {"name": "Matcha", "grams_left": 390},
        {"name": "Oolong", "grams_left": 250},
        {"name": "White", "grams_left": 200},
        {"name": "Black", "grams_left": 220},
        {"name": "Pu-erh", "grams_left": 1500},
        {"name": "Rooibos", "grams_left": 300},
    ]
    anomalies = detect_outliers(sample, "grams_left")
    for tea in sample:
        flag = " <- АНОМАЛИЯ" if tea["grams_left"] in anomalies else ""
        print(f"{tea['name']} ({tea['grams_left']} г){flag}")
