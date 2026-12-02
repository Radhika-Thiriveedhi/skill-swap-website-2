from app.models.user import User
from app.models.skill import UserSkill, WantedSkill

class MatchingService:
    @staticmethod
    def get_matches_for_user(user, limit=10):
        """
        Find learning partner recommendations for a given user.
        Calculates smart matching percentage using complementary skills.
        """
        if not user or not user.is_authenticated:
            return []

        my_offered_skills = {s.skill_name.strip().lower(): s for s in user.offered_skills.all()}
        my_wanted_skills = {w.skill_name.strip().lower(): w for w in user.wanted_skills.all()}

        if not my_offered_skills and not my_wanted_skills:
            return []

        other_users = User.query.filter(User.id != user.id, User.is_active == True).all()
        scored_matches = []

        for other in other_users:
            their_offered = {s.skill_name.strip().lower(): s for s in other.offered_skills.all()}
            their_wanted = {w.skill_name.strip().lower(): w for w in other.wanted_skills.all()}

            # Check if other teaches something user wants
            i_learn_from_them = []
            for w_name, w_obj in my_wanted_skills.items():
                for o_name, o_obj in their_offered.items():
                    if w_name in o_name or o_name in w_name:
                        i_learn_from_them.append((o_obj.skill_name, o_obj.proficiency_level))

            # Check if user teaches something other wants
            they_learn_from_me = []
            for o_name, o_obj in my_offered_skills.items():
                for w_name, w_obj in their_wanted.items():
                    if o_name in w_name or w_name in o_name:
                        they_learn_from_me.append((o_obj.skill_name, o_obj.proficiency_level))

            # If no direct skill connection at all, check category overlap
            score = 0
            match_type = 'None'

            if i_learn_from_them and they_learn_from_me:
                # Perfect 2-way mutual skill swap!
                match_type = 'Mutual Skill Swap'
                score = 80
                score += min(len(i_learn_from_them) * 5, 10)
                score += min(len(they_learn_from_me) * 5, 10)
            elif i_learn_from_them:
                # 1-way mentorship / learning match
                match_type = 'Mentor Match'
                score = 60
                score += min(len(i_learn_from_them) * 10, 20)
            elif they_learn_from_me:
                # 1-way teach match
                match_type = 'Learner Match'
                score = 50
                score += min(len(they_learn_from_me) * 10, 20)
            else:
                # Check category affinity
                my_cats = {s.category.lower() for s in user.offered_skills.all()} | {w.category.lower() for w in user.wanted_skills.all()}
                their_cats = {s.category.lower() for s in other.offered_skills.all()} | {w.category.lower() for w in other.wanted_skills.all()}
                overlap = my_cats.intersection(their_cats)
                if overlap:
                    match_type = 'Category Affinity'
                    score = 35 + min(len(overlap) * 5, 15)

            if score > 0:
                # Factor in other user's reputation & completed sessions
                avg_rating = other.average_rating()
                if avg_rating >= 4.5:
                    score += 5
                elif avg_rating >= 4.0:
                    score += 3
                
                # Cap score at 99% (honest, human score feeling)
                final_score = min(score, 99)

                scored_matches.append({
                    'user': other,
                    'score': final_score,
                    'match_type': match_type,
                    'i_learn': [item[0] for item in i_learn_from_them],
                    'they_learn': [item[0] for item in they_learn_from_me],
                    'rating': avg_rating,
                    'reviews_count': other.total_reviews_count(),
                    'sessions_completed': other.completed_sessions_count()
                })

        # Sort by highest score first
        scored_matches.sort(key=lambda m: m['score'], reverse=True)
        return scored_matches[:limit]
