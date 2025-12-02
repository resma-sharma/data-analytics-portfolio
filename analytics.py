from utils import compute_sleep_score

def overall_average_duration(records):
    durations = [duration for record in records for duration, _ in record.segments]
    if not durations:
        return 0
    return round(sum(durations) / len(durations), 2)

def best_sleep_day(records):
    if not records:
        return None
    return max(records, key=lambda r: r.average_sleep_score()).date

def detect_under_sleep_days(records, threshold):
    return [record.date for record in records if any(duration < threshold for duration, _ in record.segments)]
     
def detect_spike(durations, *, threshold=2):
    for i in range(1, len(durations)):
        if abs(durations[i] - durations[i - 1]) >= threshold:
            return True
    return False

def duration_trend(durations):
    trend = []
    for i in range(1, len(durations)):
        if durations[i] > durations[i - 1]:
            trend.append('up')
        elif durations[i] < durations[i - 1]:
            trend.append('down')
        else:
            trend.append('same')
    return trend

def average_sleep_score_across_days(records):
    all_scores = [compute_sleep_score(duration, quality_score) for record in records for duration, quality_score in record.segments]
    if not all_scores:
        return 0
    return round(sum(all_scores) / len(all_scores), 2)