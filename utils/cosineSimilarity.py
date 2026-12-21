import numpy as np

def calculate_similarity(embedding1,embedding2):
    vector1=np.array(embedding1)
    vector2=np.array(embedding2)
    similarity=np.dot(vector1,vector2)/(
        np.linalg.norm(vector1)*np.linalg.norm(vector2)
    )
    return float(similarity)
