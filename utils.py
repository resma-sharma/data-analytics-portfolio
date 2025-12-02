def quality_label(score):
    if score >= 85:
        return "Excellent"
    elif score >=70:
        return "Good"
    elif score >= 50:
        return "Fair"
    else:
        return "Poor"
def normalize_quality(score, current_max=100):
    if current_max==0:
        return 0
    normalized = (score / current_max) *100
    return round(normalized, 2)
def compute_sleep_score(duration, quality_score):
    duration_component = min(duration / 8.0, 1.0) * 60
    quality_component = quality_score * 0.4
    final_score = duration_component + quality_component
    return round(min(final_score, 100), 2)
