from diagrams import Diagram, Cluster, Edge
from diagrams.programming.flowchart import (
    Action,
    Database,
    Decision,
    Document,
    InputOutput,
    Preparation,
    StartEnd,
)

with Diagram(
    "Connect People - Avaliação de Desafios To-Be",
    filename="to-be-avaliacao-desafio",
    outformat="png",
    direction="TB",
    show=False,
    graph_attr={
        "fontsize": "16",
        "bgcolor": "white",
        "pad": "0.5",
        "nodesep": "0.8",
        "ranksep": "1.0",
        "dpi": "200",
    },
):
    with Cluster("Tutor"):
        preparacao = Preparation("Cadastro do desafio\npor nível")
        criterios = Document("Critérios de\navaliação")
        avaliacao = Action("Avaliação do\nrepositório")
        feedback = Document("Feedback\nregistrado")
        preparacao >> criterios >> avaliacao >> feedback

    with Cluster("Plataforma Connect People"):
        banco = Database("Desafios e\nsubmissões")
        aprovado = Decision("Desafio\naprovado?")
        progresso = Action("Atualiza nível\ne histórico do perfil")
        criterios >> banco
        avaliacao >> aprovado
        aprovado >> Edge(label="Sim") >> progresso
        aprovado >> Edge(label="Não") >> feedback
        feedback >> Edge(label="Nova tentativa") >> banco

    with Cluster("Candidato"):
        submissao = InputOutput("Submissão do\nrepositório")
        perfil = StartEnd("Perfil profissional\ncom histórico")
        banco >> submissao >> avaliacao
        progresso >> perfil