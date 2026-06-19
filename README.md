# 📰 ArticleCluster AI

## Intelligent Article Clustering and Summarization System using NLP and Transformer Models

### 📌 Overview

ArticleCluster AI is an NLP-based document intelligence system that automatically collects, processes, clusters, and summarizes large collections of articles. The system leverages modern Natural Language Processing techniques, transformer-based embeddings, and machine learning algorithms to group semantically similar articles and generate concise cluster-wise summaries.

The project helps users quickly understand large volumes of textual information by organizing related articles into meaningful topics and producing human-readable summaries for each cluster.

---

## 🚀 Features

* Automated article collection and processing
* Text cleaning and preprocessing
* Semantic embedding generation using Sentence Transformers
* Article clustering using K-Means
* Transformer-based abstractive summarization
* Cluster-wise topic discovery
* JSON and text report generation
* Easy-to-use modular architecture

---

## 🎯 Problem Statement

With the rapid growth of digital content, manually organizing and understanding large collections of articles becomes difficult and time-consuming. Traditional keyword-based grouping methods often fail to capture semantic relationships between documents.

This project addresses the challenge by using transformer embeddings and clustering techniques to automatically group similar articles and generate concise summaries, enabling faster information consumption and knowledge discovery.

---

## 🧠 Methodology

### 1. Data Collection

Articles are collected through web scraping or loaded from a local dataset.

### 2. Text Preprocessing

The collected articles undergo:

* Lowercasing
* Stop-word removal
* Noise removal
* Text normalization

### 3. Embedding Generation

The cleaned articles are converted into dense vector representations using:

* Sentence Transformers
* all-MiniLM-L6-v2 model

These embeddings capture semantic relationships between documents.

### 4. Article Clustering

K-Means Clustering is applied to group semantically similar articles into clusters.

### 5. Cluster-wise Summarization

Articles belonging to the same cluster are combined and summarized using Hugging Face Transformer-based summarization models.

### 6. Output Generation

The system produces:

* Cluster summaries
* JSON reports
* Human-readable text reports

---

## 🏗️ System Architecture

```text
Article Collection
        │
        ▼
Text Preprocessing
        │
        ▼
Sentence Embeddings
        │
        ▼
K-Means Clustering
        │
        ▼
Cluster Formation
        │
        ▼
Transformer Summarization
        │
        ▼
Final Cluster-wise Summaries
```

---

## 📊 Sample Output

The system groups related articles together and generates summaries such as:

### Cluster 1

* ICC Men's T20 World Cup updates
* Match highlights
* Team announcements

Summary:
A collection of articles discussing upcoming tournaments, match results, squad announcements, and World Cup preparations.

### Cluster 2

* Women's cricket developments
* International rankings
* Emerging players

Summary:
Articles covering women's cricket achievements, rankings updates, and player performances.

### Cluster 3

* ICC Criiio Program
* Cricket development initiatives

Summary:
Articles focused on cricket promotion programs and global participation initiatives.

---

## 🛠️ Technologies Used

### Programming Language

* Python

### NLP Libraries

* NLTK
* Transformers
* Sentence Transformers

### Machine Learning

* Scikit-Learn
* K-Means Clustering

### Data Processing

* Pandas
* NumPy

### Web Scraping

* Requests
* BeautifulSoup

### Deep Learning

* PyTorch

---

## 📂 Project Structure

```text
ArticleCluster-AI/
│
├── scraper.py
├── preprocess.py
├── embeddings.py
├── clustering.py
├── summarizer.py
├── utils.py
├── app.py
│
├── data/
│   └── raw/
│       └── articles.txt
│
├── outputs/
│   ├── clusters.json
│   ├── summaries.json
│   └── final_output.txt
│
├── requirements.txt
└── README.md
```

---

## 📈 Workflow

1. Scrape articles from online sources.
2. Clean and preprocess text data.
3. Generate semantic embeddings.
4. Cluster articles based on semantic similarity.
5. Generate cluster-wise summaries.
6. Save results in JSON and text formats.

---

## 🔥 Applications

* News Aggregation Systems
* Research Paper Organization
* Knowledge Management Systems
* Content Recommendation Platforms
* Digital Libraries
* Topic Discovery Systems
* Information Retrieval Applications

---

## 📋 Installation

### Clone Repository

```bash
git clone https://github.com/your-username/ArticleCluster-AI.git
cd ArticleCluster-AI
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Project

```bash
python app.py
```

---

## 📊 Results

The system successfully:

* Extracts meaningful semantic representations from articles
* Groups related documents into clusters
* Generates coherent cluster-level summaries
* Reduces information overload
* Improves content organization and accessibility

---

## 🔮 Future Enhancements

* Dynamic cluster selection
* Topic modeling integration
* Interactive dashboard visualization
* Multi-language article support
* Real-time news stream clustering
* Advanced summarization using Large Language Models
* Hybrid clustering techniques

---

## 🎓 Learning Outcomes

Through this project, the following concepts were explored:

* Natural Language Processing
* Sentence Embeddings
* Transformer Models
* Document Clustering
* Text Summarization
* Information Retrieval
* Machine Learning Pipelines

---

## 🏁 Conclusion

ArticleCluster AI demonstrates how modern NLP and machine learning techniques can be combined to automatically organize large collections of articles into meaningful groups and generate concise summaries. By leveraging transformer embeddings and clustering algorithms, the system improves information accessibility and enables efficient knowledge discovery from unstructured textual data.

---

## 🏷️ Keywords

Natural Language Processing, Document Clustering, Article Clustering, Text Summarization, Transformer Models, Sentence Embeddings, Machine Learning, K-Means Clustering, Information Retrieval, NLP Pipeline
