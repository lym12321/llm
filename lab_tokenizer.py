from tokenizers import Tokenizer, models, pre_tokenizers, decoders

with open('data/xiyouji.txt', 'r') as f: corpus = f.readlines()

print(corpus)

def train_bpe(vocab_size):
    tokenizer = Tokenizer(models.BPE)