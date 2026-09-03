import math
def get_cosine_similarity(vec_a, vec_b):
    if len(vec_a) != len(vec_b):
        raise ValueError("两个向量必须相同维度")
    dot_sum = sum(x * y for x, y in zip(vec_a, vec_b))
    norm_sum = math.sqrt(sum(x * x for x in vec_a) * sum(x * x for x in vec_b))
    return dot_sum / norm_sum

if __name__ == "__main__":
    print(get_cosine_similarity([1,2,3], [4,5,6]))