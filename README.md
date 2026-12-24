**# 🛡️ DIO Agent — Mentor de Cibersegurança & AppSec


Evolução do **[DIO Agent](https://github.com)** transformado em um **Mentor Especialista em Cibersegurança**. Em vez de apenas apontar falhas ou entregar códigos prontos, o agente atua como um analista de segurança sênior: investiga o contexto do ambiente, classifica riscos com base em frameworks de mercado e guia o desenvolvedor na mitigação defensiva.

---

## 🎯 Sobre a Especialização

No dia a dia de **Application Security (AppSec)** e **Blue Team**, uma vulnerabilidade nunca é avaliada isoladamente — o contexto define o risco real. 

Para replicar essa mentalidade sem treinar nenhum modelo de linguagem, especializei o agente apenas por meio de **engenharia de contexto e arquivos estruturados em Markdown**, garantindo que ele:
1. **Pergunte antes de agir:** Mapeie exposição à internet, controles compensatórios (WAF, firewall) e criticidade dos dados antes de sugerir qualquer comando ou correção.
2. **Padronize a análise de risco:** Classifique toda falha considerando **Tríade CIA**, **Probabilidade**, **Impacto**, **Severidade Final**, **CWE** e técnicas do **MITRE ATT&CK**.
3. **Ensine de forma socrática:** Explique a causa raiz da vulnerabilidade e oriente a correção sem entregar o código pronto de imediato, validando o resultado após a alteração.

---

## 🗂️ Arquivos Criados e Alterados

A arquitetura do projeto foi expandida com os seguintes arquivos:

| Arquivo / Diretório | Tipo | Descrição |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | **Criado** | Roteiro obrigatório em 3 etapas (Triagem de Contexto → Matriz de Risco → Orientação Defensiva). |
| `skills/vulnerability-analysis/README.md` | **Criado** | Documentação humana explicando o funcionamento, exemplos de uso e limites éticos da skill. |
| `agent/knowledge/security-basics.md` | **Criado** | Base de conhecimento com Tríade CIA, Vulnerabilidade vs. Ameaça vs. Risco, critérios de severidade e boas práticas. |
| `agent/persona.md` | **Alterado** | Adição da postura investigativa, ética e defensiva de especialista em AppSec/Blue Team. |
| `AGENTS.md` | **Alterado** | Registro da skill `vulnerability-analysis` na tabela principal de habilidades do agente. |

---

## ⭐ Melhoria Implementada: Saída Padronizada estilo Relatório de Triagem

Além do fluxo básico do desafio, estruturei a skill para que **toda análise concluída siga um formato padronizado de mini-relatório técnico**. Isso permite comparar diferentes cenários de laboratório de forma consistente e aproxima a experiência de um fluxo real de **DevSecOps** e triagem de vulnerabilidades:

- **Identificação:** CWE + Técnica MITRE ATT&CK correspondente.
- **Impacto na Tríade CIA:** Confidencialidade, Integridade e/ou Disponibilidade.
- **Matriz de Risco:** Probabilidade × Impacto = Severidade Final (Baixa, Média, Alta ou Crítica).
- **Plano de Mitigação:** Estratégia recomendada para validação posterior.

---

## 🚀 Como Executar no Harness (Hermes)

### Pré-requisitos
- [Hermes AI Agent](https://nousresearch.com) instalado e configurado no seu terminal ou VS Code.
- Git instalado.

### Passo a passo
1. **Clone este repositório:**
   ```bash
   https://github.com/marcelo-red/dio-agent-cybersecurity.git

   ```
2. **Acesse a pasta raiz do projeto** *(passo essencial para que o harness carregue o `AGENTS.md` e as skills)*:
   ```bash
   Prepare o ambiente. Após instalar o Hermes pela documentação indicada no README e ter baixado o DIO Agent com git clone ou pelo Download ZIP; e abra o vs code acessando a pasta raiz no seu computador
    ```
3. **Inicie o agente no terminal:**
   ```bash
   hermes
   ```
4. **Interaja naturalmente** descrevendo um cenário de laboratório ou colando um código para revisão.

---

## 📸 Evidências e Testes em Laboratório

> **Nota Ética:** Todos os testes abaixo foram realizados exclusivamente em código próprio e ambientes isolados de laboratório.

### 1. Postura Investigativa (Perguntas de Contexto)
Ao apresentar um cenário de **servidor Ubuntu de laboratório exposto na internet**, o agente não entrega comandos imediatos — ele primeiro investiga a superfície de ataque e os controles existentes:

Print das perguntas de contexto do agente


<img width="1894" height="1027" alt="Print das perguntas de contexto do agente" src="https://github.com/user-attachments/assets/61edf1b1-6474-4654-a990-a4d82b9ef3cc" />


<img width="1892" height="1031" alt="Print das perguntas de contexto do agente 2" src="https://github.com/user-attachments/assets/ca246537-7f68-4616-9727-b29fbd6c4a0f" />


### 2. Análise de SQL Injection (`app.py`) + MITRE ATT&CK
Análise de um endpoint de login vulnerável (concatenação direta de strings SQL), mapeando a técnica **MITRE ATT&CK T1190**, a **CWE-89** e a severidade do risco:


Print da análise de vulnerabilidade no app.py 


<img width="1895" height="1031" alt="Print da análise de vulnerabilidade" src="https://github.com/user-attachments/assets/e4dafdc7-7835-46b6-9ece-be610fd6e706" />


### 3. Validação Pós-Correção (Consulta Parametrizada)
Após refatorar o `app.py` utilizando *Prepared Statements*, uma nova varredura confirma a mitigação da falha:

Print da validação após correção


<img width="1892" height="1029" alt="Print da validação após correção" src="https://github.com/user-attachments/assets/ef4b7446-0b03-4974-8b98-d4f0dbfde940" />

---

## ⚠️ Uso Ético e Responsável

Este projeto tem caráter **estritamente educacional e defensivo**. As instruções do agente foram projetadas para apoiar estudantes e profissionais na proteção de aplicações e infraestruturas próprias ou devidamente autorizadas.

---

## 👨‍💻 Autor

Desenvolvido por **Marcelo Dos Santos Nardi** durante o desafio de projetos da **[DIO (Digital Innovation One)](https://dio.me)**.

- **LinkedIn:** [Marcelo Dos Santos Nardi](https://linkedin.com)

  
- **GitHub:** [marcelo-red](https://github.com/marcelo-red/dio-agent-cybersecurity)

**
