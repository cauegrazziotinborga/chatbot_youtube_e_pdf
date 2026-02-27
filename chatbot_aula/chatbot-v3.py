import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import YoutubeLoader

api_key = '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'
os.environ['GROQ_API_KEY'] = api_key

chat = ChatGroq(model='llama-3.3-70b-versatile')

url = 'https://www.youtube.com/watch?v=j4J5U2ZSGmg'

loader = YoutubeLoader.from_youtube_url(
    url,
    language=['pt']
)
lista_documentos = loader.load()

documento = ''
for doc in lista_documentos:
    documento = documento + doc.page_content
#print(documento)

template = ChatPromptTemplate.from_messages([
    ('system', 'Você é um assistente amigável que possui as seguintes informações para dar as suas respostas: {informacoes}'),
    ('user', '{entrada}')
])

chain = template | chat

resposta = chain.invoke({
    'informacoes': documento,
    'entrada': 'Sobre o que fala essa música do vídeo?'
})
print(resposta.content)