from langchain_community.embeddings import DashScopeEmbeddings
from cos_sim import get_cosine_similarity
#创建模型对象
model = DashScopeEmbeddings()

vec_base = model.embed_query("我喜欢你")
cmp_lst = model.embed_documents(["我爱你", "我稀饭你", "今晚吃啥", "我喜欢你"])
print(vec_base)

for vec in cmp_lst:
    print(f"相似度是: {get_cosine_similarity(vec_base, vec)}")
