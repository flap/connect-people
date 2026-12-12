from diagrams import Diagram, Cluster, Edge
from diagrams.programming.flowchart import (
    Action,
    Database,
    Decision,
    Document,
    InputOutput,
    StartEnd,
)

with Diagram(
    "Connect People - Jornada do Candidato To-Be",
    filename="to-be-jornada-candidato",
    outformat="png",
    direction="LR",
    show=False,
    graph_attr={
        "fontsize": "16",
        "bgcolor": "white",
        "pad": "0.5",
        "nodesep": "0.7",
        "ranksep": "1.1",
        "dpi": "200",
    },
):
    with Cluster("Candidato"):
        cadastro = StartEnd("Cadastro\nna plataforma")
        perfil = InputOutput("Perfil profissional\nou link do LinkedIn")
        cadastro >> perfil

    with Cluster("Plataforma Connect People"):
        nivel = Decision("Nível\nselecionado")
        desafios = Database("Desafios\npor nível")
        submissao = Action("Submissão do\ndesafio com repo")
        perfil >> nivel >> desafios >> submissao

    with Cluster("Tutor"):
        avaliacao = Action("Avaliação do\nrepositório")
        feedback = Document("Feedback\nestruturado")
        submissao >> avaliacao >> feedback

    with Cluster("Evolução"):
        evolui = Decision("Apto ao\npróximo nível?")
        feedback >> evolui
        evolui >> Edge(label="Não") >> desafios

    with Cluster("Empresa"):
        busca = Action("Busca de\nprofissionais")
        vaga = Document("Vaga\ndivulgada")
        contratacao = StartEnd("Contratação")
        evolui >> Edge(label="Sim") >> busca
        busca >> vaga >> contratacao