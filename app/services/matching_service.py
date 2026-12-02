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
