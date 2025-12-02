from utils import compute_sleep_score, quality_label

class DailySleepRecord:
    """
    A class to represent a single day's sleep data.
    """
    def __init__(self, date, segments):
        """
        Initialize the DailySleepRecord.
        """
        self.date = date
        self.segments = segments
   
    def average_quality(self):
        if not self.segments:
            return 0
        total_quality_score = sum (quality_score for _, quality_score in self.segments)
        number_of_segments = len (self.segments)
        average =  total_quality_score / number_of_segments
        return round(average,2)

    def total_duration (self):
        if not self.segments:
            return 0
        total_sleep_hours = sum (duration for duration, _ in self.segments)
        return round(total_sleep_hours, 2)
   
    def is_restful (self, duration_threshold=7, quality_threshold=75):
        return all (duration >= duration_threshold and quality_score >= quality_threshold for duration, quality_score in self.segments)
    
    def average_sleep_score(self):
        if not self.segments:
            return 0
        scores = [compute_sleep_score(duration, quality_score) for duration, quality_score in self.segments]
        return round(sum(scores) / len(scores), 2)

    def summary(self):
        avg_quality = self.average_quality()
        total_duration = self.total_duration()
        avg_score = self.average_sleep_score()
        label = quality_label(avg_quality)
        return {
            "date": self.date,
            "avg_quality": avg_quality,
            "total_duration": total_duration,
            "avg_sleep_score": avg_score,
            "quality_label": label
        }
    