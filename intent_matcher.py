from faq_data import faq_dict

def match_intent(user_input):

    for question, answer in faq_dict.items():
        if user_input.lower() in question.lower():
            return answer

    return None