import requests
from langchain.chat_models import ChatOpenAI
from langchain.agents import Tool, initialize_agent
from langchain.agents import AgentType

# Substitua com suas chaves
OPENAI_API_KEY = "cole-aqui-sua-chave"
WEATHER_API_KEY = "cole-aqui-sua-chave"

# Função para pegar o clima
def obter_clima(cidade, api_key):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={api_key}&units=metric&lang=pt_br"
    response = requests.get(url)
    if response.status_code != 200:
        return f"Não foi possível obter o clima para {cidade}."
    data = response.json()
    clima = data['weather'][0]['description']
    temperatura = data['main']['temp']
    return f"O clima em {cidade} está {clima} com temperatura de {temperatura}°C."

# Tool do LangChain
clima_tool = Tool(
    name="Obter Clima",
    func=lambda cidade: obter_clima(cidade, WEATHER_API_KEY),
    description="Recebe o nome de uma cidade e retorna o clima atual."
)

# Modelo de chat
llm = ChatOpenAI(
    openai_api_key=OPENAI_API_KEY,
    model_name="gpt-3.5-turbo",
    temperature=0.7
)

# Agente
agent = initialize_agent(
    tools=[clima_tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# Mapeamento de estados para cidades
estado_para_cidade = {
    "SP": "São Paulo",
    "RJ": "Rio de Janeiro",
    "MG": "Belo Horizonte",
    "BA": "Salvador",
    "RS": "Porto Alegre"
}

estado = input("De qual estado você é? (Ex: SP, RJ, MG) ").upper()
cidade = estado_para_cidade.get(estado, "São Paulo")

# Executa o agente
recomendacao = agent.run(
    f"Qual passeio turístico você recomendaria para alguém que mora em {estado}, considerando o clima atual em {cidade}?"
)
print(recomendacao)
