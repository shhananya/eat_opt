# tools/seo_feature_extractor.py

def extract_seo_features(html_content):
    # Dummy SEO feature extraction (you can replace with real parsing later)
    return {
        "title_length": len(html_content.split("<title>")[1].split("</title>")[0]) if "<title>" in html_content else 0,
        "has_meta_description": "<meta name=\"description\"" in html_content.lower(),
        "num_h1_tags": html_content.lower().count("<h1>"),
    }

def calculate_seo_score(features):
    # Simple scoring logic for demo
    score = 0
    if 30 < features["title_length"] < 65:
        score += 30
    if features["has_meta_description"]:
        score += 40
    if features["num_h1_tags"] >= 1:
        score += 30
    return score
