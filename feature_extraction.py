import re
from urllib.parse import urlparse

def extract_features(url):
    features = []
    features.append(len(url))
    features.append(1 if "@" in url else 0)
    features.append(1 if "-" in url else 0)
    features.append(url.count("."))
    features.append(1 if "https" in url else 0)
    features.append(len(re.findall(r'\d', url)))
    return features
