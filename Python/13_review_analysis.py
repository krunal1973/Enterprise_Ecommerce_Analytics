import pandas as pd

# Load cleaned dataset
df = pd.read_csv("../Data/cleaned_data/master_ecommerce_data.csv")

# Remove rows with missing review score
review_df = df.dropna(subset=["review_score"])

# Review score distribution
review_distribution = (
    review_df.groupby("review_score", as_index=False)
    .agg(
        total_reviews=("review_id", "count")
    )
    .sort_values("review_score")
)

# Revenue by review score
revenue_by_review = (
    review_df.groupby("review_score", as_index=False)
    .agg(
        total_revenue=("total_price", "sum")
    )
    .sort_values("review_score")
)

# Average review score by state
review_score_by_state = (
    review_df.groupby("customer_state", as_index=False)
    .agg(
        average_review_score=("review_score", "mean")
    )
    .sort_values("average_review_score", ascending=False)
)

# Display results
print("\nReview Score Distribution")
print(review_distribution)

print("\nRevenue By Review Score")
print(revenue_by_review)

print("\nAverage Review Score By State")
print(review_score_by_state.head(10))

# Export reports
review_distribution.to_csv(
    "../Reports/review_score_distribution.csv",
    index=False
)

revenue_by_review.to_csv(
    "../Reports/revenue_by_review_score.csv",
    index=False
)

review_score_by_state.to_csv(
    "../Reports/review_score_by_state.csv",
    index=False
)

print("\nReview reports exported successfully.")