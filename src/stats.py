import re


def create_skill_stats(json_skills):
    skills = {}
    for skill in json_skills:
        skills[skill] = 0
    return skills


def reset_values(field):
    for f in field:
        field[f] = 0


def analyze_demand(offers, skills, synonyms):
    reset_values(skills)
    for skill in skills:
        for offer in offers:
            for sysnonym in synonyms[skill]:
                if re.search(
                    rf"\b{re.escape(sysnonym.lower())}(?!\w)",
                    offer["description"].lower(),
                ):
                    skills[skill] += 1
                    break


def print_ranking(offers, skills, title):
    print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
    print(f"-------------{title}:--------------")
    for skill in sorted(skills, key=skills.get, reverse=True):
        if not len(offers):
            return None
        percent = (skills[skill] * 100) / len(offers)
        if not skills[skill] == 0:
            print(f"{skill}: appears in {percent:.1f}% of the offers")
        else:
            print(f"{skill} not requested")
    print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
