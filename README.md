<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/banner-cisei-smartgrid-lab-dark.png">
    <img src="docs/assets/img/banner-cisei-smartgrid-lab-light.png" alt="CISEI SmartGrid Lab — Wireless Backhaul Network Research. Plataforma de pesquisa da PUCPR em comunicações para sistemas elétricos inteligentes: 900 MHz e LTE privada; configurar, executar, observar, reproduzir.">
  </picture>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/sub--GHz-450_MHz_%C2%B7_900_MHz-0072B2?style=flat-square" alt="Faixas sub-GHz: 450 MHz e 900 MHz">
  <img src="https://img.shields.io/badge/pLTE-Banda_31-0072B2?style=flat-square" alt="LTE privada na Banda 31">
  <img src="https://img.shields.io/badge/simula%C3%A7%C3%A3o-ns--3-009E73?style=flat-square" alt="Simulação: ns-3">
  <img src="https://img.shields.io/badge/RAN-srsRAN_4G-009E73?style=flat-square" alt="RAN: srsRAN 4G">
  <img src="https://img.shields.io/badge/core-Open5GS-009E73?style=flat-square" alt="Core de rede: Open5GS">
  <br>
  <img src="https://img.shields.io/badge/an%C3%A1lise_RF-Anritsu_S332E-D55E00?style=flat-square" alt="Análise de RF: Anritsu S332E">
  <img src="https://img.shields.io/badge/SDR-ADALM--Pluto-D55E00?style=flat-square" alt="SDR: ADALM-Pluto">
  <img src="https://img.shields.io/badge/SDR-USRP_B210-D55E00?style=flat-square" alt="SDR: USRP B210">
  <img src="https://img.shields.io/badge/SDR-LimeSDR-D55E00?style=flat-square" alt="SDR: LimeSDR">
  <br>
  <img src="https://img.shields.io/badge/IA-PyTorch-CC79A7?style=flat-square" alt="IA: PyTorch">
  <img src="https://img.shields.io/badge/GPU-NVIDIA_A2_%C2%B7_CUDA-CC79A7?style=flat-square" alt="GPU: NVIDIA A2 com CUDA">
  <img src="https://img.shields.io/badge/agentes_de_IA-tr%C3%A1fego_smart_grid-CC79A7?style=flat-square" alt="Agentes de IA para tráfego smart grid">
  <img src="https://img.shields.io/badge/licen%C3%A7a-CC--BY--4.0-555555?style=flat-square" alt="Documentação sob CC BY 4.0">
</p>

# CISEI SmartGrid Lab

> **PT-BR** — Plataforma de pesquisa aplicada para experimentos em cenários configuráveis, reproduzíveis e orientados por evidências em redes de comunicação para sistemas elétricos inteligentes.
>
> **EN** — An applied-research platform for experiments in configurable, reproducible, evidence-driven scenarios in communication networks for smart electric systems.

[Português](#português) · [English](#english)

## Visão da Plataforma / Platform Overview

As redes de comunicação de *backhaul* sem fio conectam ativos distribuídos aos centros de operação. Planejá-las e avaliá-las com segurança exige experimentos controlados, instrumentos de observação confiáveis e resultados cuja origem possa ser examinada e reproduzida.

Wireless backhaul networks connect distributed assets to operational centers. Planning and evaluating them safely requires controlled experiments, trustworthy observation, and results whose origin can be examined and reproduced.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/experimental-environments-dark.svg">
    <img src="docs/assets/img/experimental-environments-light.svg" alt="Fluxo vertical: pergunta de pesquisa, cenário configurável, ambientes físico, virtual ou emulado e simulado; experimento híbrido como composição desses ambientes; observação, dados com proveniência e análise responsável.">
  </picture>
</p>

<p align="center"><sub>Fonte: <a href="docs/assets/src/experimental-environments-light.puml">PlantUML claro</a> · <a href="docs/assets/src/experimental-environments-dark.puml">PlantUML escuro</a></sub></p>

O diagrama mostra como uma pergunta de pesquisa pode se tornar um cenário configurável, sendo executada em um ou mais ambientes experimentais e produzindo observações, dados rastreáveis e análises que sustentam decisões responsáveis. Experimentos híbridos combinam explicitamente dois ou mais ambientes primários em uma mesma execução — por exemplo, equipamentos e enlaces físicos com funções virtualizadas, emulação controlada ou modelos simulados — mantendo claras as fronteiras, as interfaces e os limites de validade de cada parte do resultado.

The diagram shows how a research question becomes a configurable scenario, runs in one or more experimental environments, and produces observations, traceable data, and analysis that support responsible decisions. Hybrid experiments explicitly combine two or more primary environments in a single execution — for example, physical equipment and links with virtualized functions, controlled emulation, or simulated models — while keeping the boundaries, interfaces, and validity limits of each part of the result clear.

| Pilar / Pillar                                                                                                 | Papel na Plataforma / Role in the Platform                                                                                                                                                                                     |
| -------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Comunicações sem fio para sistemas elétricos inteligentes / Wireless communications for smart electric systems | Investiga conectividade de *backhaul* e comportamentos de rede relevantes para aplicações críticas. / Investigates backhaul connectivity and network behavior relevant to critical applications.                               |
| Infraestrutura programável / Programmable infrastructure                                                       | Explora SDN, NFV, roteamento e automação como instrumentos de experimentação. / Explores SDN, NFV, routing, and automation as experimental instruments.                                                                        |
| Observabilidade e evidência / Observability and evidence                                                       | Produz métricas, eventos, rastros e resultados com contexto experimental explícito. / Produces metrics, events, traces, and results with explicit experimental context.                                                        |
| Simulação e gêmeos digitais / Simulation and digital twins                                                     | Compara ambientes e calibra modelos contra medições quando a pergunta de pesquisa exigir. / Compares environments and calibrates models against measurement when the research question requires it.                            |
| Dados e análise / Data and analysis                                                                            | Organiza proveniência, qualidade e reutilização responsável de dados experimentais. / Organizes provenance, quality, and responsible reuse of experimental data.                                                               |
| Inteligência artificial progressiva / Progressive artificial intelligence                                      | Avalia diagnóstico, recomendação e recuperação sob limites explícitos de segurança, autorização e supervisão. / Evaluates diagnosis, recommendation, and recovery within explicit safety, authorization, and oversight limits. |

## Português

### Sobre a Plataforma

O CISEI SmartGrid Lab é uma plataforma de pesquisa aplicada, de horizonte contínuo, do CISEI/PUC-PR. Ela reúne infraestrutura física, ambientes virtualizados, simulação, emulação de tráfego, observabilidade, automação e gestão de dados para investigar redes de comunicação que sustentam sistemas elétricos inteligentes.

A plataforma transforma questões de pesquisa e problemas técnicos em cenários controlados. Cada experimento deve declarar o ambiente, a configuração pretendida, os critérios de avaliação e o contexto necessário para que seus resultados possam ser examinados e, quando aplicável, reproduzidos.

### Enquadramento da Pesquisa com CIMO

Propõe-se a adoção incremental da lógica **CIMO — Contexto, Intervenção, Mecanismo e Resultado (*Outcome*)** para estruturar estudos que investiguem por que uma intervenção produz determinado resultado em condições específicas. A proposta adapta ao domínio de engenharia a lógica de proposições de desenho discutida por Denyer, Tranfield e van Aken `[Denyer2008]`. A adaptação desloca deliberadamente o sentido de *mecanismo*: na formulação de origem ele é **gerativo** — o modo como agentes respondem a um contexto —, enquanto aqui assume a forma de um **mediador observável** entre intervenção e resultado. O deslocamento é o que torna a lógica aplicável a sistemas técnicos, e também o que exige os pressupostos e controles declarados adiante.

| Elemento | Aplicação ao estudo |
| --- | --- |
| **Contexto** | Ambiente experimental, topologia, condições de enlace, carga, versões e restrições que delimitam a validade da conclusão. |
| **Intervenção** | Alteração reproduzível em configuração, tráfego ou modo de decisão, acompanhada de uma condição de comparação explícita. |
| **Mecanismo** | Processo que se espera que explique o efeito, com observações capazes de distingui-lo de explicações alternativas. |
| **Resultado** | Desfecho primário, limiar de efeito útil, incerteza e efeitos indesejados, incluindo custos computacionais e de comunicação. |

**Exemplo de pergunta:** sob condições declaradas de enlace e carga (**C**), a adaptação coordenada do tráfego concorrente (**I**), por meio da redução da disputa pelo meio (**M**), preserva os critérios de serviço SCADA e alcança o efeito mínimo útil pré-declarado em relação a cada comparador, após contabilizar o custo de coordenação (**O**)?

**Contrastes pré-declarados:** a intervenção é comparada, separadamente, com (i) decisão centralizada e (ii) decisão distribuída sem coordenação. A pergunta de efetividade (a intervenção supera o comparador?) é distinta da pergunta mecanicista (o efeito decorre da redução da disputa pelo meio?) e deve ser avaliada com critérios próprios.

**Observação do mecanismo:** a hipótese mecanicista deve produzir previsões observáveis que permitam distingui-la de explicações alternativas. A instrumentação disponível, porém, **não é simétrica entre os ambientes**, e isso condiciona o desenho em vez de ser uma ressalva a declarar depois. Na bancada física, os contadores de enlace registram *desfechos de quadro* — retransmissões, descartes por fila de transmissão cheia, falhas de transmissão —, que são **consequências** da disputa pelo meio e não a disputa em si; ocupação do canal e tempo de acesso ao meio não são expostos pela instrumentação dos rádios. Grandezas desse tipo são observáveis no ambiente simulado, onde a camada de acesso é instrumentada por construção. Daí a divisão de trabalho adotada: a **pergunta de efetividade** é respondida na bancada, a **pergunta mecanicista** no ambiente simulado, e a correspondência entre os dois ambientes passa a ser ela própria objeto de calibração declarada — não um pressuposto. Quando viável, intervenções controladas ou ablações devem testar o caminho causal proposto. A observação de um possível mediador, isoladamente, não demonstra mediação causal; essa interpretação exige pressupostos e controles explícitos.

A superioridade de qualquer modo de decisão permanece uma hipótese. Reduzir tráfego útil, dispor de mais informação ou consumir mais recursos pode explicar uma melhoria aparente; essas diferenças precisam ser controladas ou explicitadas. Medir um resultado favorável, por si só, não demonstra o mecanismo proposto.

A adoção deve começar por **um estudo-piloto**, com pergunta e proposição explícitas, comparadores, observações do mecanismo e critérios de avaliação definidos antes de uma campanha confirmatória. O estudo deve vincular protocolo, cenário, execução, dados e evidências por referências versionadas. A integração desses metadados a esquemas e ferramentas de execução pode ocorrer após a avaliação do piloto.

### Capacidades de Pesquisa

- Avaliação de redes de comunicação sem fio e de *backhaul* para aplicações de sistemas elétricos inteligentes.
- Experimentos físicos, virtuais, simulados e híbridos, cada qual com limites de validade explícitos.
- Perfis configuráveis de topologia, enlace, tráfego, degradação, falha, observabilidade, aceite e recuperação.
- Simulação e avaliação de sombras e gêmeos digitais calibrados por medição.
- Observabilidade, qualidade de dados, proveniência e curadoria de resultados experimentais.
- SDN, NFV, automação e inteligência artificial para diagnóstico, recomendação e recuperação progressiva sob limites de segurança e autorização.

### Para Quem

A plataforma atende pesquisadores, estudantes, equipes técnicas parceiras, profissionais de redes, observabilidade e segurança, além de gestores de pesquisa e inovação que necessitem avaliar hipóteses em um ambiente controlado.

### Escopo e Limites

O laboratório é um ambiente de pesquisa, não uma rede de produção nem uma oferta comercial. Resultados são sempre condicionados ao ambiente experimental que os originou: uma simulação não equivale automaticamente a uma medição física, e uma medição de bancada não representa automaticamente comportamento de campo.

A plataforma evolui por incrementos baseados em evidências. Recursos descritos como planejados ou em avaliação não devem ser interpretados como capacidade operacional disponível.

### Como Interpretar os Ambientes

- **Virtual**: componentes reais de software são executados em máquinas, contêineres ou redes virtualizadas.
- **Emulado**: aplicações ou protocolos reais operam sobre um comportamento de rede ou dispositivo reproduzido de forma controlada.
- **Simulado**: um modelo computacional representa o comportamento da rede; ele permite explorar escala e condições que não estão disponíveis fisicamente, mas requer calibração e limites de validade declarados.
- **Híbrido**: não é um quarto ambiente independente. É um experimento que compõe, de modo explícito, dois ou mais ambientes primários — por exemplo, equipamento físico e funções virtualizadas.

## English

### About the Platform

CISEI SmartGrid Lab is a long-lived applied-research platform of CISEI/PUC-PR. It brings together physical infrastructure, virtualized environments, simulation, traffic emulation, observability, automation, and data management to investigate communication networks that support smart electric systems.

The platform turns research questions and technical problems into controlled scenarios. Each experiment must declare its environment, intended configuration, evaluation criteria, and the context needed for its results to be examined and, where applicable, reproduced.

### Research Framing with CIMO

Incremental adoption of **CIMO — Context, Intervention, Mechanism, Outcome** is proposed for studies investigating why an intervention produces a particular outcome under specified conditions. This proposal adapts to engineering the design-proposition logic discussed by Denyer, Tranfield, and van Aken `[Denyer2008]`. The adaptation deliberately shifts the sense of *mechanism*: in the original formulation it is **generative** — how agents respond to a context — whereas here it takes the form of an **observable mediator** between intervention and outcome. That shift is what makes the logic applicable to technical systems, and also what demands the assumptions and controls declared below.

| Element | Application to a study |
| --- | --- |
| **Context** | Experimental environment, topology, link conditions, workload, versions, and constraints that bound the conclusion's validity. |
| **Intervention** | A reproducible change in configuration, traffic, or decision mode, with an explicit comparison condition. |
| **Mechanism** | The process expected to explain the effect, with observations capable of distinguishing it from alternative explanations. |
| **Outcome** | A primary endpoint, useful-effect threshold, uncertainty, and unintended effects, including computational and communication costs. |

**Example question:** under declared link and workload conditions (**C**), does coordinated adaptation of competing traffic (**I**), through reduced contention for the medium (**M**), maintain the SCADA service criteria and achieve the predeclared minimum useful effect relative to each comparison condition, after accounting for coordination costs (**O**)?

**Predeclared contrasts:** the intervention is compared separately with (i) centralized decisions and (ii) distributed decisions without coordination. The effectiveness question (does the intervention outperform the comparison condition?) is distinct from the mechanistic question (does the effect arise from reduced contention for the medium?) and must be assessed using its own criteria.

**Mechanism observation:** the mechanistic hypothesis must yield observable predictions that distinguish it from alternative explanations. Available instrumentation, however, is **not symmetric across environments**, and this shapes the design rather than being a caveat appended afterwards. On the physical testbed, link counters record *frame outcomes* — retransmissions, transmit-queue-full discards, transmission failures — which are **consequences** of contention for the medium rather than contention itself; channel occupancy and medium access time are not exposed by the radio instrumentation. Quantities of that kind are observable in the simulated environment, where the access layer is instrumented by construction. Hence the division of labour adopted: the **effectiveness question** is answered on the testbed, the **mechanistic question** in the simulated environment, and the correspondence between the two environments becomes itself an object of declared calibration — not an assumption. Where feasible, controlled interventions or ablations should test the proposed causal pathway. Observing a potential mediator alone does not demonstrate causal mediation; that interpretation requires explicit assumptions and controls.

The superiority of any decision mode remains a hypothesis. Reducing useful traffic, having more information, or consuming more resources may explain an apparent improvement; these differences must be controlled or made explicit. Measuring a favorable outcome alone does not demonstrate the proposed mechanism.

Adoption should begin with **one pilot study**, with an explicit question and proposition, comparison conditions, mechanism observations, and evaluation criteria defined before a confirmatory campaign. The study should connect its protocol, scenario, run, data, and evidence through versioned references. Integration of this metadata into schemas and execution tools can follow evaluation of the pilot.

### Research Capabilities

- Assessment of wireless and backhaul communication networks for smart-electric-system applications.
- Physical, virtual, simulated, and hybrid experiments, each with explicit validity limits.
- Configurable profiles for topology, link behavior, traffic, degradation, failure, observability, acceptance, and recovery.
- Simulation and evaluation of digital shadows and twins calibrated with measurement.
- Observability, data quality, provenance, and curation of experimental results.
- SDN, NFV, automation, and artificial intelligence for progressive diagnosis, recommendation, and recovery within explicit safety and authorization limits.

### Who It Is for

The platform serves researchers, students, technical partners, network, observability, and security professionals, and research and innovation leaders who need to evaluate hypotheses in a controlled environment.

### Scope and Limits

The lab is a research environment, not a production network or commercial service. Results are always constrained by their experimental environment: a simulation does not automatically equal a physical measurement, and a bench measurement does not automatically represent field behavior.

The platform evolves through evidence-based increments. Resources described as planned or under evaluation must not be interpreted as available operational capability.

### How to Read the Environments

- **Virtual**: real software components run in virtual machines, containers, or virtual networks.
- **Emulated**: real applications or protocols run over controlled, reproduced network or device behavior.
- **Simulated**: a computational model represents network behavior. It allows scale and conditions that are not physically available to be explored, but requires calibration and declared validity limits.
- **Hybrid**: this is not a fourth independent environment. It is an experiment that explicitly composes two or more primary environments — for example, physical equipment and virtualized functions.

## Documentação e Referências Públicas / Public Documentation and References

| Recurso | Conteúdo |
| --- | --- |
| [Base de Conhecimento](docs/wiki/README.md) | Fundamentos dos conceitos científicos e de engenharia investigados no laboratório. / Foundations of the scientific and engineering concepts investigated in the lab. |
| [Termo de Abertura da Plataforma de Pesquisa](docs/charter.md) | Propósito, tese de valor, escopo, governança e princípios de evolução da plataforma. / Purpose, value thesis, scope, governance, and evolution principles. |
| [Glossário](docs/glossary.md) | Vocabulário usado na documentação pública. / Terms used in the public documentation. |
| [Bibliografia](docs/bibliography.bib) | Registros bibliográficos que sustentam a documentação. / Bibliographic records supporting the documentation. |
| [Como citar](CITATION.cff) | Metadados de citação do registro público. / Citation metadata for the public record. |
| [Revisão de literatura e mapa de pesquisa](https://github.com/fsd-dantas/wireless-backhaul-smartgrid-review) | Revisão pública complementar, em inglês. / Complementary public literature review, in English. |

## Acesso aos Espaços Privativos / Access to Private Workspaces

Os repositórios de pesquisa e operação do laboratório são privados. O acesso é concedido mediante solicitação e triagem pelo coordenador do laboratório.

The lab's research and operational repositories are private. Access is granted through a request and review by the laboratory coordinator.

Há três papéis para quem vem de fora da coordenação: **pesquisador(a)**, que executa experimentos e contribui com código, dados ou documentação; **revisor(a)**, que revisa e comenta resultados e documentação sem executar experimentos; e **convidado(a)**, que acompanha e estuda o material sem participar do trabalho. / There are three roles for people outside the lab coordination: **researcher**, who runs experiments and contributes code, data, or documentation; **reviewer**, who reviews and comments on results and documentation without running experiments; and **guest**, who follows and studies the material without taking part in the work.

1. Com a sua conta GitHub, abra uma [solicitação de acesso](../../issues/new?template=access-request.yml) neste repositório. Essa conta é a sua identidade no laboratório. / Using your GitHub account, open an [access request](../../issues/new?template=access-request.yml) in this repository. That account is your identity in the lab.
2. Informe o papel pretendido, o vínculo e uma justificativa curta. / State the intended role, your affiliation, and a short justification.
3. A coordenação confirma o vínculo por canal institucional e registra a decisão na *issue*. Quando aprovada, a conta recebe um convite do GitHub. / The coordination confirms the affiliation through an institutional channel and records the decision in the issue. If approved, the account receives a GitHub invitation.

> **Privacidade / Privacy:** a solicitação abre uma *issue* pública do GitHub. O formulário não pede dados pessoais; não inclua nome completo, e-mail, telefone, documentos, credenciais, dados de rede ou dados de pesquisa não publicados. The request opens a public GitHub issue. The form asks for no personal data; do not include your full name, e-mail, phone number, documents, credentials, network details, or unpublished research data.

### Elegibilidade / Eligibility

- Estudantes de pós-graduação e iniciação científica da PUC-PR com orientador(a) vinculado(a) ao laboratório. / PUC-PR graduate and undergraduate research students with an adviser affiliated with the lab.
- Docentes e pesquisadores da PUC-PR. / PUC-PR faculty members and researchers.
- Parceiros externos, mediante acordo institucional prévio. / External partners, subject to a prior institutional agreement.

## Citação, Licença e Uso Responsável / Citation, License, and Responsible Use

Use [CITATION.cff](CITATION.cff) para citar o registro público. Salvo indicação diferente no próprio arquivo, a documentação pública é licenciada sob [CC BY 4.0](LICENSE-DOCS.md).

Use [CITATION.cff](CITATION.cff) to cite the public record. Unless a file states otherwise, the public documentation is licensed under [CC BY 4.0](LICENSE-DOCS.md).

Marcas, materiais de terceiros, credenciais, topologias de campo, endereçamento, identificação de equipamentos e dados operacionais não sanitizados não são conteúdo público. Consulte o [NOTICE](NOTICE) para atribuições e exclusões.

Trademarks, third-party materials, credentials, field topology, addressing, equipment identification, and unsanitized operational data are not public content. See the [NOTICE](NOTICE) for attributions and exclusions.

## Referências Bibliográficas / Bibliographic References

As entradas seguem a ABNT NBR 6023 e correspondem a [`docs/bibliography.bib`](docs/bibliography.bib). / Entries follow ABNT NBR 6023 and correspond to [`docs/bibliography.bib`](docs/bibliography.bib).

DENYER, David; TRANFIELD, David; VAN AKEN, Joan Ernst. Developing design propositions
through research synthesis. **Organization Studies**, v. 29, n. 3, p. 393-413, 2008.
DOI: 10.1177/0170840607088020. `[Denyer2008]`
