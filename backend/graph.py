from agents.resume_agent import resume_agent
from agents.interview_agent import interview_agent
from agents.career_agent import career_agent
from agents.placement_agent import placement_agent

def route_query(query):

    text = query.lower()

    if "resume" in text:
        return resume_agent(query)

    elif "interview" in text:
        return interview_agent(query)

    elif "career" in text:
        return career_agent(query)

    else:
        return placement_agent(query)