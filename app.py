from src.scraper import scrape_icc_articles
from src.preprocess import preprocess_articles
from src.embeddings import get_embeddings
from src.clustering import cluster_documents
from src.summarizer import summarize_cluster
from src.utils import create_directories, save_json, filter_articles, load_text

from collections import defaultdict


def main():
    print("=" * 60)
    print("🏏 Cricket World Cup Article Summarization System")
    print("=" * 60)

    # Step 0: Setup folders
    create_directories()

    # Step 1: Get Articles (Scrape or Fallback)
    print("\n[1] Getting articles...")

    try:
        articles = scrape_icc_articles()
        if len(articles) == 0:
            raise Exception("No articles scraped")
        print(f"✔ Scraped {len(articles)} articles")
    except:
        print("⚠️ Scraping failed. Using local dataset...")
        articles = load_text("data/raw/articles.txt")
        print(f"✔ Loaded {len(articles)} local articles")

    # Step 2: Filter Articles
    articles = filter_articles(articles)
    print(f"✔ Articles after filtering: {len(articles)}")

    if len(articles) == 0:
        print("❌ No valid articles found. Exiting...")
        return

    # Step 3: Preprocessing
    print("\n[2] Preprocessing articles...")
    clean_articles = preprocess_articles(articles)

    # Step 4: Embeddings
    print("\n[3] Generating embeddings...")
    embeddings = get_embeddings(clean_articles)

    # Step 5: Clustering
    print("\n[4] Clustering documents...")
    k = 3  # You can change this
    labels = cluster_documents(embeddings, k=k)

    clusters = defaultdict(list)

    for i, label in enumerate(labels):
        clusters[label].append(articles[i])

    print(f"✔ Total clusters formed: {len(clusters)}")

    # Step 6: Summarization
    print("\n[5] Generating summaries...")
    summaries = {}
    clusters_output = {}

    for cluster_id, docs in clusters.items():
        print(f"\n➡ Processing Cluster {cluster_id} ({len(docs)} articles)...")

        try:
            summary = summarize_cluster(docs)
        except Exception as e:
            print(f"Error: {e}")
            summary = "Summary generation failed."

        summaries[f"Cluster_{cluster_id}"] = {
            "num_articles": len(docs),
            "summary": summary
        }

        clusters_output[f"Cluster_{cluster_id}"] = docs

    # Step 7: Pretty Console Output (📸 Screenshot Ready)
    print("\n" + "="*60)
    print("🏏 CLUSTERED SUMMARIES OUTPUT")
    print("="*60)

    for cluster_id, data in summaries.items():
        print("\n" + "-"*50)
        print(f"📌 {cluster_id}")
        print(f"📰 Number of Articles: {data['num_articles']}")
        print("\n🧠 Summary:")
        print(data['summary'])
        print("-"*50)

    # Step 8: Save Outputs
    print("\n[6] Saving results...")

    save_json("outputs/summaries.json", summaries)
    save_json("outputs/clusters.json", clusters_output)

    # Save readable text file
    with open("outputs/final_output.txt", "w", encoding="utf-8") as f:
        f.write("🏏 CLUSTERED SUMMARIES OUTPUT\n\n")

        for cluster_id, data in summaries.items():
            f.write(f"{cluster_id}\n")
            f.write(f"Number of Articles: {data['num_articles']}\n")
            f.write("Summary:\n")
            f.write(data['summary'] + "\n")
            f.write("-"*50 + "\n\n")

    print("✔ Files saved in 'outputs/' folder")

    print("\n✅ Process Completed Successfully!")


if __name__ == "__main__":
    main()