import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFLoader

api_key = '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'
os.environ['GROQ_API_KEY'] = api_key

chat = ChatGroq(model='llama-3.3-70b-versatile')

arquivo = 'edital_ifc.pdf'

loader = PyPDFLoader(arquivo)
lista_documentos = loader.load()
#print(lista_documentos)

documento = ''
for doc in lista_documentos:
    documento = documento + doc.page_content

template = ChatPromptTemplate.from_messages([
    ('system', 'Você é um assistente amigável que possui as seguintes informações para dar as suas respostas: {informacoes}'),
    ('user', '{entrada}')
])

chain = template | chat

resposta = chain.invoke({
    'informacoes': documento,
    'entrada': 'Quais são os objetivos do PDF?'
})
print(resposta.content)