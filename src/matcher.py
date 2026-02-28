import random

class TalentMatcher:
    def __init__(self):
        print("Initialized AI Talent Matcher Engine.")

    def extract_features(self, text):
        # Mock feature extraction (e.g., skills, experience years)
        return set(text.lower().split())

    def calculate_match_score(self, candidate_profile, job_description):
        candidate_skills = self.extract_features(candidate_profile['skills'])
        job_requirements = self.extract_features(job_description['requirements'])
        
        intersection = candidate_skills.intersection(job_requirements)
        score = len(intersection) / len(job_requirements) if job_requirements else 0.0
        return score

    def match_candidates(self, candidates, job):
        ranked = []
        for cand in candidates:
            score = self.calculate_match_score(cand, job)
            ranked.append((cand['id'], score))
        
        # Sort by score desc
        ranked.sort(key=lambda x: x[1], reverse=True)
        return ranked

if __name__ == "__main__":
    matcher = TalentMatcher()
    
    mock_job = {"requirements": "python go sql distributed systems"}
    mock_candidates = [
        {"id": "c1", "skills": "python java sql"},
        {"id": "c2", "skills": "python go sql distributed systems kubernetes"}
    ]
    
    results = matcher.match_candidates(mock_candidates, mock_job)
    print("Optimization results:", results)
