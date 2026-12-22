import os
"""Agentic RAG, Module 4: the RAG pipeline in depth, and agentic RAG with its evaluation (Bedrock book)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
from ml2_figs import six
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")


def pipeline():
    p = Fig(1180, 610, "The RAG pipeline in depth: parse, chunk, embed, index, and retrieve",
            "Six numbered cards. Step 1, parsing extracts clean text, tables, and images from PDF, HTML, and other "
            "files, often asynchronously. Step 2, chunking splits the text into retrieval-sized pieces; Bedrock "
            "Knowledge Bases offers default, fixed-size, hierarchical, semantic, and no chunking, and audio and video "
            "are segmented by time. Step 3, an embedding model turns each chunk into a vector, and cosine similarity "
            "compares vectors; embeddings can carry social bias. Step 4, vector stores on AWS include Aurora "
            "PostgreSQL, DocumentDB, Neptune for GraphRAG, OpenSearch, and S3 Vectors, which AWS says cuts vector "
            "costs by up to 90 percent. Step 5, exact kNN compares every vector, while HNSW and IVFFlat search a "
            "fraction; in the chapter's run, IVF with 5 of 100 clusters found 95.5 percent of the true neighbors "
            "while comparing 4.9 percent of the vectors. Step 6, retrieval returns the top k chunks, optionally "
            "reranked, fused, or summarized, through the Retrieve or RetrieveAndGenerate API.")
    six(p, [BLUE, BLUE, PURPLE, PURPLE, GREEN, GREEN], ["document", "gear", "chip", "database", "search", "check"],
        ["Parse", "Chunk", "Embed", "Store and index", "Search: kNN or ANN", "Retrieve"],
        [["Extract text, tables,", "and images from files", "PDF, HTML, DOCX, audio", "Usually asynchronous",
          "", "*Garbage in, garbage out"],
         ["Default, fixed-size,", "hierarchical, semantic,", "or no chunking", "Overlap: often 10 to 20%",
          "Media: split by time", "*No universal size"],
         ["Chunk to vector", "Cosine similarity", "Sentence and passage", "embeddings; multimodal",
          "Watch for social bias", "*Meaning as geometry"],
         ["Aurora PostgreSQL,", "DocumentDB, Neptune,", "OpenSearch, S3 Vectors",
          "S3 Vectors: up to 90%", "lower cost (AWS)", "*Match store to workload"],
         ["kNN: compare all vectors", "HNSW: layered graph", "IVFFlat: search nearest",
          "clusters; 5 of 100 found", "95.5% while comparing 4.9%", "*Trade recall for speed"],
         ["Top k chunks", "Rerank, fuse, summarize", "Retrieve or", "RetrieveAndGenerate API",
          "Mind lost in the middle", "*Order and k matter"]])
    p.save(OUT + "bk_ag4_pipeline")


def agentic():
    p = Fig(1180, 610, "Agentic RAG: plan the retrieval, check the answer, and measure both",
            "Six numbered cards. Step 1, traditional RAG retrieves once with the user's words from one source and does "
            "not check the result, which works for single-fact lookups. Step 2, agentic RAG reformulates the query, "
            "chooses among sources, and retrieves again as it learns; in the chapter's two-hop example the agent finds "
            "the founder, then searches for her birthplace. Step 3, before answering, the agent checks that the answer "
            "appears in a retrieved passage and cites its sources. Step 4, tools connect agents to knowledge: Bedrock "
            "knowledge bases, AWS services, file systems, MCP servers, browsers, and computer use. Step 5, retrieval "
            "metrics such as precision, recall, MRR, and NDCG reward relevant chunks ranked high. Step 6, generation "
            "metrics such as faithfulness, relevance, and correctness use RAGAS or Bedrock evaluations, along with "
            "latency and cost.")
    six(p, [RED, BLUE, BLUE, PURPLE, GREEN, GREEN], ["warning", "robot", "check", "nodes", "search", "checklist"],
        ["Traditional RAG", "Agentic retrieval", "Self-validation", "Tools for knowledge", "Retrieval metrics",
         "Generation metrics"],
        [["One query, user's words", "One source", "No check of results",
          "Fine for single facts", "", "*Static retrieval"],
         ["Reformulate the query", "Choose the source", "Retrieve again as it", "learns: founder, then",
          "her birthplace", "*Multi-hop retrieval"],
         ["Is the answer in a", "retrieved passage?", "Cite the sources",
          "Retry or say unknown", "", "*Check before answering"],
         ["Knowledge bases, AWS", "services, file systems", "MCP servers", "Browser and computer use",
          "", "*Least privilege per tool"],
         ["Precision and recall at k", "MRR: first hit", "NDCG: rank-discounted",
          "Same hits, rank first:", "NDCG 0.704 vs 0.384", "*Rank matters"],
         ["Faithfulness, relevance,", "correctness, coverage", "RAGAS or Bedrock",
          "evaluations", "Plus latency and cost", "*Judge the answer too"]])
    p.save(OUT + "bk_ag4_agentic")


if __name__ == "__main__":
    pipeline(); agentic()
