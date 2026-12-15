import pandas as pd
import os
import re

from sklearn.linear_model import LinearRegression


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "financial_analysis.csv"
)

COMPANIES = ["Microsoft", "Apple", "Tesla"]

METRIC_MAP = {
    "total revenue": "Total Revenue",
    "revenue": "Total Revenue",

    "net income": "Net Income",
    "income": "Net Income",
    "profit": "Net Income",

    "total assets": "Total Assets",
    "assets": "Total Assets",

    "total liabilities": "Total Liabilities",
    "liabilities": "Total Liabilities",

    "operating cash flow": "Operating Cash Flow",
    "cash flow": "Operating Cash Flow"
}

conversation_state = {
    "company": None,
    "year": None,
    "metric": None
}

MAX_FORECAST_HORIZON = 3


# ==========================================
# 2. LOAD FINANCIAL DATA
# ==========================================

def load_financial_data():

    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    data = pd.read_csv(DATA_PATH)

    required_columns = [
        "Company",
        "Year",
        "Total Revenue",
        "Net Income",
        "Total Assets",
        "Total Liabilities",
        "Operating Cash Flow"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    data["Company"] = (
        data["Company"].astype(str).str.strip()
    )

    data["Year"] = pd.to_numeric(
        data["Year"], errors="coerce"
    )

    numeric_columns = required_columns[2:]

    for column in numeric_columns:

        data[column] = pd.to_numeric(
            data[column]
            .astype(str)
            .str.replace(r"[$,]", "", regex=True),
            errors="coerce"
        )

    data = data.dropna(
        subset=["Company", "Year"]
    )

    data["Year"] = data["Year"].astype(int)

    print("\nFinancial Dataset Loaded Successfully!")
    print("Total Records:", len(data))

    return data


df = load_financial_data()

LATEST_YEAR = int(df["Year"].max())


# ==========================================
# 3. FINANCIAL DATA RETRIEVAL
# ==========================================

def get_financial_answer(company, year, metric):

    metric_column = METRIC_MAP.get(metric.lower())

    if metric_column is None:
        return "Unsupported financial metric."

    result = df[
        (df["Company"].str.lower() == company.lower()) &
        (df["Year"] == int(year))
    ]

    if result.empty:
        return "Financial data not available."

    value = result.iloc[0][metric_column]

    if pd.isna(value):
        return "Financial value is unavailable."

    return (
        f"\nFINANCIAL INFORMATION\n"
        f"Company: {company}\n"
        f"Year: {year}\n"
        f"Metric: {metric_column}\n"
        f"Value: ${value:,.0f} million"
    )


# ==========================================
# 4. COMPANY COMPARISON
# ==========================================

def compare_companies(company1, company2, year, metric):

    metric_column = METRIC_MAP.get(metric.lower())

    if metric_column is None:
        return "Unsupported financial metric."

    data = df[
        (df["Company"].str.lower().isin(
            [company1.lower(), company2.lower()]
        )) &
        (df["Year"] == year)
    ]

    data1 = data[
        data["Company"].str.lower() == company1.lower()
    ]

    data2 = data[
        data["Company"].str.lower() == company2.lower()
    ]

    if data1.empty or data2.empty:
        return "Financial data not available."

    value1 = data1.iloc[0][metric_column]
    value2 = data2.iloc[0][metric_column]

    if pd.isna(value1) or pd.isna(value2):
        return "Financial values are unavailable."

    difference = abs(value1 - value2)

    if value1 > value2:
        higher = company1

    elif value2 > value1:
        higher = company2

    else:
        higher = "Both companies"

    return (
        f"\nCOMPANY COMPARISON ({year})\n"
        f"{company1}: ${value1:,.0f} million\n"
        f"{company2}: ${value2:,.0f} million\n"
        f"Difference: ${difference:,.0f} million\n"
        f"Higher {metric_column}: {higher}"
    )


# ==========================================
# 5. HISTORICAL FINANCIAL ANALYSIS
# ==========================================

def compare_years(company, metric, year1, year2):

    metric_column = METRIC_MAP.get(metric.lower())

    if metric_column is None:
        return "Unsupported financial metric."

    data = df[
        (df["Company"].str.lower() == company.lower()) &
        (df["Year"].isin([year1, year2]))
    ]

    if data["Year"].nunique() < 2:
        return "Historical financial data not available."

    value1 = data[
        data["Year"] == year1
    ][metric_column].iloc[0]

    value2 = data[
        data["Year"] == year2
    ][metric_column].iloc[0]

    if pd.isna(value1) or pd.isna(value2):
        return "Financial values are unavailable."

    difference = value2 - value1

    if value1 != 0:
        growth = (difference / abs(value1)) * 100
        growth_text = f"{growth:.2f}%"

    else:
        growth_text = "Not calculable (base value is zero)"

    if difference > 0:
        trend = "Increased"

    elif difference < 0:
        trend = "Decreased"

    else:
        trend = "Remained unchanged"

    return (
        f"\nHISTORICAL FINANCIAL ANALYSIS\n"
        f"Company: {company}\n"
        f"Metric: {metric_column}\n\n"
        f"{year1}: ${value1:,.0f} million\n"
        f"{year2}: ${value2:,.0f} million\n\n"
        f"Absolute Change: ${difference:,.0f} million\n"
        f"Percentage Change: {growth_text}\n"
        f"Trend: {trend}"
    )


# ==========================================
# 6. FUTURE FINANCIAL PREDICTION
# ==========================================

def predict_financial_value(company, metric, future_year):

    metric_column = METRIC_MAP.get(metric.lower())

    if metric_column is None:
        return "Unsupported financial metric."

    if future_year <= LATEST_YEAR:
        return (
            "Please select a year after "
            f"{LATEST_YEAR} for prediction."
        )

    forecast_distance = future_year - LATEST_YEAR

    if forecast_distance > MAX_FORECAST_HORIZON:
        return (
            "Prediction is limited to "
            f"{MAX_FORECAST_HORIZON} years beyond "
            "the latest available data."
        )

    historical_data = df[
        df["Company"].str.lower() == company.lower()
    ][["Year", metric_column]].dropna()

    historical_data = (
        historical_data
        .groupby("Year", as_index=False)[metric_column]
        .mean()
        .sort_values("Year")
    )

    if historical_data["Year"].nunique() < 3:
        return (
            "At least three different historical years "
            "are required for prediction."
        )

    # Prepare training data

    X = historical_data[["Year"]]
    y = historical_data[metric_column]

    # Create and train model

    model = LinearRegression()

    model.fit(X, y)

    # Predict future financial value

    future_data = pd.DataFrame({
        "Year": [future_year]
    })

    prediction = model.predict(future_data)[0]

    # Calculate historical model fit (descriptive only)

    r2 = model.score(X, y)

    return (
        f"\nFUTURE FINANCIAL ESTIMATE\n"
        f"Company: {company}\n"
        f"Metric: {metric_column}\n"
        f"Target Year: {future_year}\n\n"
        f"Estimated Value: ${prediction:,.0f} million\n"
        f"Model: Linear Regression\n"
        f"Historical Years Used: "
        f"{', '.join(map(str, historical_data['Year']))}\n"
        f"Training R-squared: {r2:.3f}\n\n"
        f"IMPORTANT DISCLAIMER:\n"
        f"This is an experimental statistical estimate, "
        f"not an actual financial result or reliable forecast. "
        f"It uses limited historical observations and "
        f"does not account for future business conditions."
    )


# ==========================================
# 7. QUESTION IDENTIFICATION
# ==========================================

def identify_company(question):

    return [
        company for company in COMPANIES
        if company.lower() in question
    ]


def identify_metric(question):

    for key in sorted(
        METRIC_MAP,
        key=len,
        reverse=True
    ):

        if re.search(
            rf"\b{re.escape(key)}\b",
            question
        ):
            return key

    return None


def identify_years(question):

    return [
        int(year)
        for year in re.findall(
            r"\b20\d{2}\b",
            question
        )
    ]


# ==========================================
# 8. MAIN CHATBOT RESPONSE
# ==========================================

def chatbot_response(question):

    question = question.lower().strip()

    mentioned_companies = identify_company(question)

    years = identify_years(question)

    metric = identify_metric(question)

    prediction_intent = bool(
        re.search(
            r"\b(predict|prediction|forecast|estimate|"
            r"projection|future|will)\b",
            question
        )
    )

    # Update conversation memory

    if mentioned_companies:
        conversation_state["company"] = (
            mentioned_companies[0]
        )

    if metric:
        conversation_state["metric"] = metric

    company = conversation_state["company"]

    metric = conversation_state["metric"]

    # --------------------------------------
    # COMPANY COMPARISON
    # --------------------------------------

    if len(mentioned_companies) == 2:

        if len(years) != 1 or not metric:
            return (
                "Please mention exactly one year "
                "and a financial metric for comparison."
            )

        return compare_companies(
            mentioned_companies[0],
            mentioned_companies[1],
            years[0],
            metric
        )

    # --------------------------------------
    # HISTORICAL YEAR COMPARISON
    # --------------------------------------

    if len(years) >= 2:

        if not company or not metric:
            return (
                "Please mention a company "
                "and financial metric."
            )

        return compare_years(
            company,
            metric,
            years[0],
            years[1]
        )

    # --------------------------------------
    # FUTURE PREDICTION
    # --------------------------------------

    if years and years[0] > LATEST_YEAR:

        if not company:
            return "Please mention a company."

        if not metric:
            return "Please mention a financial metric."

        if not prediction_intent:
            return (
                f"Actual data is available only up to "
                f"{LATEST_YEAR}. You can ask me to "
                "predict a future value using historical data."
            )

        conversation_state["year"] = years[0]

        return predict_financial_value(
            company,
            metric,
            years[0]
        )

    # --------------------------------------
    # INDIVIDUAL FINANCIAL RETRIEVAL
    # --------------------------------------

    if years:
        conversation_state["year"] = years[0]

    year = conversation_state["year"]

    if not company:
        return (
            "Please mention Microsoft, Apple or Tesla."
        )

    if not year:
        return (
            "Please mention a financial year."
        )

    if not metric:
        return (
            "Please mention revenue, net income, "
            "assets, liabilities or cash flow."
        )

    return get_financial_answer(
        company,
        year,
        metric
    )


# ==========================================
# 9. HELP COMMAND
# ==========================================

def show_help():

    print("""
========================================
       FINANCIAL CHATBOT HELP
========================================

FINANCIAL INFORMATION:

What was Microsoft's revenue in 2025?

HISTORICAL ANALYSIS:

Compare Apple's revenue in 2023 and 2025.

COMPANY COMPARISON:

Compare Microsoft and Tesla revenue in 2025.

FUTURE PREDICTION:

Predict Microsoft's revenue for 2027.

Predict Apple's net income for 2026.

SUPPORTED COMPANIES:

Microsoft, Apple, Tesla

SUPPORTED METRICS:

Revenue
Net Income
Assets
Liabilities
Operating Cash Flow

COMMANDS:

help  - Display help
reset - Reset conversation memory
exit  - Close chatbot

========================================
""")


# ==========================================
# 10. RESET CONVERSATION
# ==========================================

def reset_conversation():

    for key in conversation_state:
        conversation_state[key] = None

    return "Conversation memory has been reset."


# ==========================================
# 11. INTERACTIVE CHATBOT
# ==========================================

def run_chatbot():

    print("\n" + "=" * 45)

    print("       FINANCIAL ANALYSIS CHATBOT")

    print("=" * 45)

    print(
        "\nAsk questions about Microsoft, Apple and Tesla."
    )

    print("Type 'help' for available commands.")

    print("Type 'exit' to stop.\n")

    while True:

        user_input = input("You: ").strip()

        if not user_input:

            print("Chatbot: Please enter a question.")
            continue

        if user_input.lower() == "exit":

            print(
                "\nChatbot: Thank you for using "
                "Financial Chatbot!"
            )

            break

        elif user_input.lower() == "help":

            show_help()
            continue

        elif user_input.lower() == "reset":

            print(
                "Chatbot:",
                reset_conversation()
            )

            continue

        try:

            response = chatbot_response(
                user_input
            )

            print("\nChatbot:", response, "\n")

        except (ValueError, IndexError, KeyError) as error:

            print(
                "Chatbot: Unable to process this question."
            )

            print("Error:", error)


# ==========================================
# 12. START APPLICATION
# ==========================================

if __name__ == "__main__":

    run_chatbot()
