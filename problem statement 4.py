
from StudyMate import AssistantV2
import os

def watson_response(text, session_id):
    assistant = AssistantV2(
        version='2021-11-27',
        iam_apikey=os.environ["IBM_API_KEY"],
        url=os.environ["IBM_ASSISTANT_URL"]
    )
    response = assistant.message(
        assistant_id=os.environ["IBM_ASSISTANT_ID"],
        session_id=session_id,
        input={'text': text}
    ).get_result()
    return response['output']['generic']['text']

def create_session():
    assistant = AssistantV2(
        version='2021-11-27',
        iam_apikey=os.environ["IBM_API_KEY"],
        url=os.environ["IBM_ASSISTANT_URL"]
    )
    session_id = assistant.create_session(
        assistant_id=os.environ["IBM_ASSISTANT_ID"]
    ).get_result()['session_id']
    return session_id
    User(Bhagath)

    [Streamlit UI]


    [PDF parsing]     pyMuPDF
    [Text Chunking&Embedding]     HuggingFace


    [FAISS Vector Store]


     User enters a question
    

    [Semantic Search(FAISS)]


    [Context+Query  Mistral LLM]  Generates answer

    [Answer displayed to user]



    


