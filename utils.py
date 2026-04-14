import pandas as pd

def convert_to_dataframe(data):
    return pd.DataFrame(data, columns=[
        "ID", "Date", "Topic", "Subtopic",
        "Questions", "Time", "Difficulty"
    ])

def extract_score(feedback):
    try:
        for line in feedback.split("\n"):
            if "Score:" in line:
                return int(line.split(":")[1].strip())
    except:
        return 0
    return 0