"""Rule-based financial chatbot (logic from notebooks/GenAIChatbot.ipynb)."""
from io import StringIO

import pandas as pd

SAMPLE_CSV = """period,total_revenue,net_income,gross_margin_pct,opex,cash_and_equivalents
2023,125000000,9000000,54.2,51000000,33000000
2024,137000000,12100000,55.6,52050000,41200000
"""


class DataStore:
    def __init__(self, df: pd.DataFrame):
        self.df = df.sort_values("period").reset_index(drop=True)

    def latest(self):
        return self.df.iloc[-1].to_dict()

    def latest_and_prev(self):
        latest = self.df.iloc[-1].to_dict()
        prev = self.df.iloc[-2].to_dict() if len(self.df) > 1 else None
        return latest, prev


def fmt_currency(x: float) -> str:
    return f"${x:,.0f}"


def fmt_pct(x: float) -> str:
    return f"{x:.1f}%"


def make_handlers(store: DataStore):
    def total_revenue(_: str) -> str:
        latest = store.latest()
        return f"Total revenue: {fmt_currency(latest['total_revenue'])} (period {int(latest['period'])})."

    def net_income_change(_: str) -> str:
        latest, prev = store.latest_and_prev()
        if not prev:
            return "Not enough data to calculate change."
        delta = latest["net_income"] - prev["net_income"]
        pct = (delta / prev["net_income"] * 100) if prev["net_income"] else 0
        direction = "increased" if delta >= 0 else "decreased"
        return (f"Net income {direction} by {fmt_currency(abs(delta))} "
                f"({pct:.1f}%) from {int(prev['period'])} to {int(latest['period'])}.")

    def gross_margin(_: str) -> str:
        latest = store.latest()
        return f"Gross margin: {fmt_pct(latest['gross_margin_pct'])} (period {int(latest['period'])})."

    def opex(_: str) -> str:
        latest = store.latest()
        return f"Operating expenses: {fmt_currency(latest['opex'])} (period {int(latest['period'])})."

    def cash_on_hand(_: str) -> str:
        latest = store.latest()
        return f"Cash on hand: {fmt_currency(latest['cash_and_equivalents'])} (period {int(latest['period'])})."

    return {
        "what is the total revenue?": total_revenue,
        "how has net income changed over the last year?": net_income_change,
        "what is the gross margin?": gross_margin,
        "what are operating expenses?": opex,
        "what is cash on hand?": cash_on_hand,
    }


class SimpleChatbot:
    def __init__(self, store: DataStore):
        self.handlers = make_handlers(store)
        self.supported = list(self.handlers.keys())

    @staticmethod
    def normalize(q: str) -> str:
        return q.strip().lower()

    def reply(self, user_query: str) -> str:
        handler = self.handlers.get(self.normalize(user_query))
        if handler:
            return handler(user_query)
        return ("Sorry, I can only answer predefined queries. "
                f"Try: {', '.join(self.supported)}")


def load_sample_bot() -> SimpleChatbot:
    return SimpleChatbot(DataStore(pd.read_csv(StringIO(SAMPLE_CSV))))
