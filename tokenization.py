import tiktoken 

encoder = tiktoken.encoding_for_model('gpt-4o')

print("Vocab Size" , encoder.n_vocab)   #200k vocab size

text = "the can sat on the mat"

tokens =encoder.encode(text)

print("Tokens :" ,tokens) #Tokens : [3086, 665, 10139, 402, 290, 2450]

my_tokens =[3086, 665, 10139, 402, 290, 2450]
decodetoiken =encoder.decode(my_tokens)
print("the word:" ,decodetoiken)
