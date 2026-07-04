import pandas as pd
import json
tweets = []
for line in open('data/keyword-malioboro.json', 'r', encoding='UTF-8'):
    tweets.append(json.loads(line))
df = pd.json_normalize(tweets)
len(df)