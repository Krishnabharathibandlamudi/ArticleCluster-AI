from sklearn.cluster import KMeans

def cluster_documents(embeddings, k=4):
    kmeans = KMeans(n_clusters=k, random_state=42)
    labels = kmeans.fit_predict(embeddings)
    return labels