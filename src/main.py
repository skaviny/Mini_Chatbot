import pandas as pd
from config import client, MODEL_NAME
from prompt import prompt1, prompt2, prompt3


df = pd.read_csv("data/data.csv")

sample_data = df.head(10).to_string(index=False)

all_prompts = [
    ("Prompt 1 - Sales Analysis", prompt1(sample_data)),
    ("Prompt 2 - Data Analysis", prompt2(sample_data)),
    ("Prompt 3 - ML Analysis", prompt3(sample_data))
]

for title, pr in all_prompts:
    print(title + "\n")

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=pr
    )

    print(response.text + "\n")