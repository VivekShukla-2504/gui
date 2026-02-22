import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.cluster.util import cosine_distance
import numpy as np
import networkx as nx

nltk.download('punkt')
nltk.download('stopwords')

def preprocess_text(text):
    # Tokenize the text into sentences
    sentences = sent_tokenize(text)
    
    # Tokenize each sentence into words
    word_tokens = [word_tokenize(sentence.lower()) for sentence in sentences]
    
    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [[word for word in tokens if word not in stop_words] for tokens in word_tokens]
    
    return filtered_tokens

def sentence_similarity(sent1, sent2, word_embeddings):
    # Calculate the similarity between two sentences using cosine similarity
    vector1 = np.mean([word_embeddings[word] for word in sent1 if word in word_embeddings], axis=0)
    vector2 = np.mean([word_embeddings[word] for word in sent2 if word in word_embeddings], axis=0)
    return 1 - cosine_distance(vector1, vector2)

def build_similarity_matrix(sentences, word_embeddings):
    # Build a similarity matrix between sentences
    similarity_matrix = np.zeros((len(sentences), len(sentences)))
    for i in range(len(sentences)):
        for j in range(len(sentences)):
            if i != j:
                similarity_matrix[i][j] = sentence_similarity(sentences[i], sentences[j], word_embeddings)
    return similarity_matrix

def generate_summary(text, num_sentences):
    # Preprocess the text
    sentences = preprocess_text(text)
    
    # Build the word embeddings
    word_embeddings = {}
    for sentence in sentences:
        for word in sentence:
            if word not in word_embeddings:
                word_embeddings[word] = np.random.rand(300,)
    
    # Build the similarity matrix
    similarity_matrix = build_similarity_matrix(sentences, word_embeddings)
    
    # Apply PageRank algorithm
    nx_graph = nx.from_numpy_array(similarity_matrix)
    scores = nx.pagerank(nx_graph)
    
    # Sort the sentences based on their scores
    ranked_sentences = sorted(((scores[i], sentence) for i, sentence in enumerate(sentences)), reverse=True)
    
    # Select the top 'num_sentences' sentences for the summary
    summary = ' '.join([sent for score, sent in ranked_sentences[:num_sentences]])
    
    return summary

# Example usage
text = "Your input text here."
summary = generate_summary(text, 3)
print(summary)