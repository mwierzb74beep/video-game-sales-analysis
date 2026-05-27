import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read in csv file as dataframe
df = pd.read_csv("vgchartz-2024.csv")
# Drop box art image links as it's unneeded
df.drop("img", axis = 1, inplace = True)
# Change Release Date to Datetime format to make manouvering easier
df["release_date"] = pd.to_datetime(df["release_date"], errors='coerce')
df["year"] = df["release_date"].dt.year
#print(df["year"].iloc[0]) To check if it worked correctly

#Scatter plot of Score vs Sales, colored by Year of Release to check for trends
plt.scatter(df["critic_score"], df["total_sales"], c=df["year"], cmap="RdYlGn", alpha=0.3, edgecolors='none')
plt.xlabel("Critic Score")
plt.ylabel("Total Sales (Millions)")
plt.title("Critic Scores vs Sales Numbers by Year")
plt.show()
# Same graph process, but with Log scale to improve visibility
scatter = plt.scatter(df["critic_score"], df["total_sales"], c=df["year"], cmap="RdYlGn", alpha=0.3, edgecolors='none')
plt.colorbar(scatter, label="Year")
plt.yscale('log')
plt.xlabel("Critic Score")
plt.ylabel("Log of Total Sales (Millions)")
plt.title("Critic Scores vs Sales Numbers by Year (Log Version)")
plt.show()

# Melting Regions into Separate Rows for Group By
df_melted = df.melt(
    id_vars = ["title", "year", "genre"],
    value_vars = ["na_sales", "jp_sales", "pal_sales", "other_sales"],
    var_name = "region",
    value_name = "sales"
)
region_totals = df_melted.groupby("region")["sales"].sum()
region_totals.plot(kind="bar")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales (millions)")
plt.tight_layout()
plt.show()

# Track how region sales change over time
region_year = df_melted.groupby(["year", "region"])["sales"].sum().reset_index()

sns.lineplot(data=region_year, x="year", y="sales", hue="region")
plt.title("Sales by Region Over Time")
plt.xlabel("Year")
plt.ylabel("Total Sales (millions)")
plt.tight_layout()
plt.show()
# Try to explain dropoff of values after 2020
print(df.groupby("year")["title"].count().tail(10))

# Plot only up to 2020 instead
region_year = region_year[region_year["year"] <= 2020]
sns.lineplot(data=region_year, x = "year", y = "sales", hue = "region")
plt.title("Sales by Region Over Time")
plt.xlabel("Year")
plt.ylabel("Total Sales (Millions)")
plt.tight_layout()
plt.show()


# Tracking Sales by Genre over time
# Group games by year and total genre, summing up total sales for each
genre_year = df.groupby(['year', 'genre'])['total_sales'].sum().reset_index()
# Only keep genres with more than 500 million sales
top_genres = df.groupby("genre")["total_sales"].sum()
top_genres = top_genres[top_genres > 500].index
genre_year = genre_year[genre_year["genre"].isin(top_genres)]
genre_year = genre_year[genre_year["year"] <= 2020]
sns.lineplot(data = genre_year, x = "year", y = "total_sales", hue = "genre")
plt.title("Sales by Genre Over Time")
plt.xlabel("Year")
plt.ylabel("Total Sales (Millions)")
plt.tight_layout()
plt.show()


# Finding average critic score for each developer
df_clean = df.dropna(subset=["critic_score"])
# df_clean.to_csv("vg_sales_clean.csv", index=False) Export cleaned csv file for later use
dev_counts = df_clean.groupby("developer")["title"].count()
top_devs = dev_counts[dev_counts >= 10].index # Only include developers with at least 10 scores

dev_scores = df_clean[df_clean["developer"].isin(top_devs)].groupby("developer")["critic_score"].mean().reset_index()
dev_scores = dev_scores.sort_values(by = "critic_score") # Sorting by score for visibility
# Boxplot of Critic Scores
sns.boxplot(data = dev_scores, x = "critic_score")
plt.title("Average Critic Scores")
plt.xlabel("Score")
plt.tight_layout()
plt.show()

# Barplot by Developer (Top 10 and Bottom 10)
top_10 = dev_scores.nlargest(10, "critic_score")
bottom_10 = dev_scores.nsmallest(10, "critic_score")
top_bottom = pd.concat([top_10, bottom_10])
top_bottom = top_bottom.sort_values(by = "critic_score", ascending = False)

colors = ["steelblue"] * 10 + ["tomato"] * 10 # Color to sort best and worst more visually
sns.barplot(data=top_bottom, x="developer", y="critic_score", palette=colors)

plt.title("Best and Worst Average Critic Scores")
plt.xlabel("Developer")
plt.ylabel("Average Score")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
