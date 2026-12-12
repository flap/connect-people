from diagrams import Diagram, Cluster, Edge
from diagrams.programming.flowchart import (
    Action,
    Decision,
    Document,
    InputOutput,
    StartEnd,
)

with Diagram(
    "Connect People - Processo de Recrutamento As-Is",
    filename="as-is-recrutamento",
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
    with Cluster("Candidato"):
        inicio = StartEnd("Busca por uma vaga")
        curriculo = Document("Currículo em\nmúltiplos canais")
        inicio >> curriculo

    with Cluster("Processo Manual", graph_attr={"bgcolor": "#f5f5f5"}):
        triagem = Action("Triagem manual\nde currículos")
        entrevista = Action("Entrevistas sem\ncritério padronizado")
        curriculo >> triagem >> entrevista

    with Cluster("Pontos de Dor", graph_attr={"bgcolor": "#fff0f0"}):
        sem_feedback = Action("Candidato sem\nfeedback estruturado")
        sem_nivel = Decision("Nível real do\ncandidato conhecido?")
        entrevista >> sem_feedback
        entrevista >> sem_nivel

    with Cluster("Empresa"):
        vaga = InputOutput("Vaga divulgada\nem job boards")
        contratacao = StartEnd("Contratação")
        vaga >> triagem
        sem_nivel >> Edge(label="Não") >> sem_feedback
        sem_nivel >> Edge(label="Sim") >> contratacao