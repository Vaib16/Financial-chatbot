# Financial Chatbot Prototype (BCG GenAI Job Simulation)

Two parts from the BCG GenAI virtual job simulation:

1. **Financial KPI analysis:** pandas analysis of Microsoft, Apple and Tesla financial statement figures over three fiscal years.
2. **Rule-based chatbot:** answers a fixed set of financial questions from structured data, with a Streamlit front end.

## 1. Financial KPI analysis (`notebooks/BCG_GENAI.ipynb`)
- Combines three years of figures per company: total revenue, net income, total assets, total liabilities and operating cash flow
- Computes year-on-year growth for each metric, net margin, operating cash-flow margin and leverage (liabilities ÷ assets)
- Calculates CAGR per company and plots each metric's trend

## 2. Rule-based chatbot (`notebooks/GenAIChatbot.ipynb`, `src/`)
Answers five predefined questions from a small table of sample figures:
- What is the total revenue?
- How has net income changed over the last year?
- What is the gross margin?
- What are operating expenses?
- What is cash on hand?

Anything else gets a fallback reply listing the supported questions. Matching is exact (case-insensitive); there is no NLP.

## Project structure
```
.
├── notebooks/
│   ├── BCG_GENAI.ipynb       # KPI analysis
│   └── GenAIChatbot.ipynb    # chatbot logic, step by step
├── src/
│   ├── chatbot.py            # chatbot logic as a module
│   └── app.py                # Streamlit front end
├── data/                     # place the Excel extracts here (not included)
└── requirements.txt
```

## Quickstart
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
streamlit run src/app.py
```

## Limitations and next steps
- The chatbot uses sample figures; next step is to load the KPI table from the analysis notebook
- Replace exact matching with intent matching or an LLM for free-text questions
- Add source references (filing and period) to each answer
