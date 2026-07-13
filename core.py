from supervisor import supervisor
def get_response(user_input):
    responses = supervisor(user_input)
    final_answer = "\n\n---\n\n".join(responses)
    return final_answer