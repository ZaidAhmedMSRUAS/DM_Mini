import sys
import os

# Add project root to Python path
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from hierarchy.concept_hierarchy import hierarchy


# =========================================================
# EXPAND TRANSACTIONS USING CONCEPT HIERARCHY
# =========================================================

def expand_transaction(transaction, hierarchy):
    expanded = []

    for item in transaction:
        item = item.lower()
        expanded.append(item)

        if item in hierarchy:
            expanded.extend(hierarchy[item])

    return list(set(expanded))


# =========================================================
# CONVERT TRANSACTIONS TO DATAFRAME
# =========================================================

def transactions_to_dataframe(transactions):
    unique_items = set(item for t in transactions for item in t)

    encoded_data = []

    for t in transactions:
        row = {item: (item in t) for item in unique_items}
        encoded_data.append(row)

    return pd.DataFrame(encoded_data)


# =========================================================
# RUN APRIORI
# =========================================================

def run_apriori(df, min_support=0.3):
    freq_items = apriori(
        df,
        min_support=min_support,
        use_colnames=True
    )

    return freq_items


# =========================================================
# GENERATE ASSOCIATION RULES
# =========================================================

def generate_rules(freq_items, min_confidence=0.5):
    rules = association_rules(
        freq_items,
        metric="confidence",
        min_threshold=min_confidence
    )

    return rules


# =========================================================
# MULTILEVEL FILTERING
# =========================================================

LEVELS = {
    "high": [
        "dairy",
        "bakery",
        "beverage",
        "snacks",
        "grocery",
        "fruits",
        "vegetables",
        "meat"
    ],

    "medium": [
        "milk",
        "bread",
        "hot drinks",
        "sweeteners",
        "fresh fruits",
        "root vegetables",
        "processed meat"
    ],

    "low": [
        "whole milk",
        "brown bread",
        "coffee",
        "chocolate",
        "apple",
        "onion",
        "sausage"
    ]
}


def filter_by_level(transactions, level_items):
    filtered = []

    for t in transactions:
        filtered.append(
            [item for item in t if item in level_items]
        )

    return filtered


# =========================================================
# SAVE RULES
# =========================================================

def save_rules(rules, level):
    os.makedirs("outputs", exist_ok=True)

    file_path = f"outputs/rules_{level}.csv"

    rules.to_csv(file_path, index=False)


# =========================================================
# SIMPLE PATTERN DETECTION
# =========================================================

def detect_pattern(transaction, hierarchy):
    expanded = expand_transaction(transaction, hierarchy)

    if "dairy" in expanded and "bakery" in expanded:
        return "🛒 Strong Shopping Pattern"

    elif "beverage" in expanded:
        return "☕ Beverage Preference Detected"

    else:
        return "📦 General Purchase"


# =========================================================
# MAIN EXECUTION
# =========================================================

if __name__ == "__main__":

    transactions = load_transactions_from_csv(
        "data/transactions.csv"
    )

    expanded_transactions = [
        expand_transaction(t, hierarchy)
        for t in transactions
    ]
    # -----------------------------------------------------
    # EXPAND TRANSACTIONS
    # -----------------------------------------------------

    expanded_transactions = [
        expand_transaction(t, hierarchy)
        for t in transactions
    ]

    print("\n========== EXPANDED TRANSACTIONS ==========")

    for t in expanded_transactions:
        print(t)

    # -----------------------------------------------------
    # MULTILEVEL MINING
    # -----------------------------------------------------

    for level, items in LEVELS.items():

        print(f"\n========== LEVEL: {level.upper()} ==========")

        filtered = filter_by_level(
            expanded_transactions,
            items
        )

        df = transactions_to_dataframe(filtered)

        if df.empty:
            print("No data available")
            continue

        df = df.astype(bool)

        freq_items = run_apriori(
            df,
            min_support=0.3
        )

        if freq_items.empty:
            print("No frequent itemsets")
            continue

        print("\nFrequent Itemsets:")
        print(freq_items)

        rules = generate_rules(
            freq_items,
            min_confidence=0.5
        )

        if rules.empty:
            print("No rules generated")

        else:
            print("\nAssociation Rules:")
            print(
                rules[
                    [
                        'antecedents',
                        'consequents',
                        'support',
                        'confidence',
                        'lift'
                    ]
                ]
            )

            # SAVE RULES
            save_rules(rules, level)

    # -----------------------------------------------------
    # PATTERN DETECTION TEST
    # -----------------------------------------------------

    print("\n========== PATTERN DETECTION ==========")

    test_data = [
        ["whole milk", "bread"],

        ["coffee", "cake"],

        ["apple", "onion"]
    ]

    for t in test_data:

        result = detect_pattern(t, hierarchy)

        print(f"{t} --> {result}")

    print("\n✅ RULE FILES SAVED INSIDE outputs/ FOLDER")