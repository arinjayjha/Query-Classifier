import os
import argparse
import pandas as pd
from dotenv import load_dotenv
from classifier.rule_based import classify_with_rules
from classifier.genai_fallback import classify_with_genai

CATEGORIES = [
    "billing",
    "technical_issue",
    "login_issue",
    "account_management",
    "product_information",
    "feedback",
    "other",
]

def classify_query(query: str, threshold: float):
    label, conf, trace = classify_with_rules(query)
    source = "rules"
    explanation = f"Rules matched with confidence={conf:.2f}. Top scores: {sorted(trace['scores'].items(), key=lambda x: x[1], reverse=True)[:2]}"
    if conf < threshold:
        gen = classify_with_genai(query)
        label = gen["label"] if gen["label"] in CATEGORIES else "other"
        explanation = gen["explanation"]
        source = "genai"
    return {"label": label, "source": source, "rule_confidence": conf, "explanation": explanation}

def main():
    load_dotenv()
    parser = argparse.ArgumentParser(description="Support Query Classifier (Rules + GenAI Fallback)")
    parser.add_argument("-q", "--query", type=str, help="Classify a single query string")
    parser.add_argument("-i", "--input", type=str, help="CSV input file path (must contain a text column)")
    parser.add_argument("-c", "--column", type=str, default="query", help="Column name containing text (default: query)")
    parser.add_argument("-o", "--output", type=str, help="CSV output file path")
    parser.add_argument("-t", "--threshold", type=float, default=float(os.getenv("CLASSIFIER_THRESHOLD", 0.6)), help="Rule confidence threshold for LLM fallback")
    args = parser.parse_args()

    threshold = float(args.threshold)

    if args.query:
        res = classify_query(args.query, threshold)
        print({"query": args.query, **res})
        return

    if args.input:
        if not os.path.exists(args.input):
            raise FileNotFoundError(f"Input file not found: {args.input}")
        df = pd.read_csv(args.input)
        if args.column not in df.columns:
            raise ValueError(f"Column '{args.column}' not found in the input CSV. Available: {list(df.columns)}")

        results = [classify_query(str(q), threshold) for q in df[args.column].tolist()]

        out_df = df.copy()
        out_df["label"] = [r["label"] for r in results]
        out_df["source"] = [r["source"] for r in results]
        out_df["rule_confidence"] = [r["rule_confidence"] for r in results]
        out_df["explanation"] = [r["explanation"] for r in results]

        if args.output:
            out_df.to_csv(args.output, index=False)
            print(f"Saved results to {args.output}")
        else:
            print(out_df.head().to_string(index=False))
        return

    parser.print_help()

if __name__ == "__main__":
    main()
