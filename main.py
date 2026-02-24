from __future__ import annotations

import json
import random
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# =========================
# 1. Генерация тестовых данных
# =========================
def generate_test_events(path: str = "events.json", n: int = 500) -> None:
    """Создаёт тестовый events.json если его нет"""
    signatures = [
        "SQL Injection",
        "XSS Attempt",
        "Brute Force",
        "Port Scan",
        "Malware Detected",
        "Unauthorized Access",
        "Phishing",
        "DDoS",
    ]

    events = []
    for i in range(n):
        events.append(
            {
                "id": i,
                "signature": random.choice(signatures),
                "source_ip": f"192.168.1.{random.randint(1,254)}",
                "severity": random.choice(["Low", "Medium", "High"]),
            }
        )

    with open(path, "w", encoding="utf-8") as f:
        json.dump(events, f, indent=2)

    print(f"✅ Сгенерирован тестовый файл {path} ({n} событий)")


# =========================
# 2. Загрузка данных
# =========================
def load_events(json_path: str | Path) -> pd.DataFrame:
    json_path = Path(json_path)

    if not json_path.exists():
        print("⚠ events.json не найден. Генерируем тестовые данные...")
        generate_test_events(json_path)

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return pd.DataFrame(data)


# =========================
# 3. Анализ распределения
# =========================
def signature_distribution(df: pd.DataFrame) -> pd.DataFrame:
    if "signature" not in df.columns:
        raise KeyError("В данных нет колонки 'signature'")

    counts = df["signature"].value_counts().reset_index()
    counts.columns = ["signature", "count"]
    return counts


# =========================
# 4. Построение графика
# =========================
def plot_distribution(counts: pd.DataFrame) -> None:
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(12, 6))
    ax = sns.barplot(data=counts, x="signature", y="count")
    ax.set_title("Распределение событий ИБ по типам (signature)")
    ax.set_xlabel("Тип события")
    ax.set_ylabel("Количество")
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig("signature_distribution.png", dpi=200)
    plt.show()

    print("✅ График сохранён в signature_distribution.png")


# =========================
# MAIN
# =========================
def main():
    df = load_events("events.json")

    print("\nПервые 5 строк:")
    print(df.head())

    counts = signature_distribution(df)

    print("\nРаспределение по signature:")
    print(counts)

    plot_distribution(counts)


if __name__ == "__main__":
    main()