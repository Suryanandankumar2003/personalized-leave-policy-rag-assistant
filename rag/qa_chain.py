import os
from dotenv import load_dotenv
from langchain.chains import RetrievalQA
from langchain_mistralai import ChatMistralAI
from .prompt import QA_PROMPT


def build_qa_chain(vectorstore, employee):
    load_dotenv()
    api_key = os.getenv('MISTRAL_API_KEY')
    if not api_key:
        raise ValueError('MISTRAL_API_KEY is missing. Add it in .env file.')

    llm = ChatMistralAI(
        api_key=api_key,
        model='mistral-large-latest',
        temperature=0,
    )

    retriever = vectorstore.as_retriever(
        search_type='mmr',
        search_kwargs={'k': 5, 'fetch_k': 15}
    )

    return RetrievalQA.from_chain_type(
        llm=llm,
        chain_type='stuff',
        retriever=retriever,
        return_source_documents=True,
        chain_type_kwargs={
            'prompt': QA_PROMPT.partial(
                employee_name=employee.name,
                employee_id=employee.employee_id,
                grade=employee.grade,
                leave_taken=str(employee.leave_taken),
            )
        }
    )
