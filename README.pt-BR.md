# TAR Agent (Teoria Ator-Rede)

🌐 **Idioma / Language:** [English](README.md) | **Português (Brasil)**

![Conceito do TAR Agent — Teoria Ator-Rede e Simetria Generalizada](assets/conceito-tar-agent.png)

Este projeto implementa um agente focado em ler documentos e extrair relações entre "Actantes" segundo a Teoria Ator-Rede (TAR), utilizando simetria generalizada para entidades humanas e não-humanas.
A arquitetura extrai dados via Vertex AI e os renderiza em um grafo interativo utilizando o Pyvis.

## Arquitetura

![Diagrama da Arquitetura do TAR Agent](assets/arquitetura-tar-agent.png)

## Exemplo de Grafo Gerado

A captura abaixo ilustra um exemplo de rede socio-técnica renderizada pelo agente em `mapa_ator_rede.html` (com física `barnesHut`, categorias cromáticas para actantes humanos, técnicos, institucionais e naturais, além de tooltips interativos com o papel na rede):

![Captura de um Grafo Gerado pelo TAR Agent](assets/captura-grafo-tar.png)

## Estrutura de Pastas

A estrutura segue o padrão de organização em módulos Python para um agente:

```text
tar-agent/
├── app/                  # Módulo principal da aplicação
│   ├── __init__.py
│   ├── main.py           # Orquestração (Vertex AI, leitura e chamadas)
│   ├── prompt.py         # Prompt epistemológico e instrução do sistema
│   ├── schemas.py        # Modelos Pydantic para o Output Estruturado (JSON)
│   └── visualize.py      # Geração do grafo interativo com Pyvis
├── assets/               # Recursos visuais bilíngues (conceito, arquitetura e grafo)
├── documentos/           # (Criada automaticamente) Pasta onde você colocará os arquivos .txt
├── requirements.txt      # Dependências do projeto
├── LICENSE               # Licença MIT
├── README.md             # Documentação em inglês
└── README.pt-BR.md       # Documentação em português
```

## Como Usar

1. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Adicione os documentos:**
   Coloque seus arquivos `.txt` dentro do diretório `documentos/`.

3. **Configure as credenciais do Google Cloud / Gemini:**
   O agente utiliza a Vertex AI por meio do Google GenAI SDK (`google-genai`). Certifique-se de estar autenticado e defina o ID do seu projeto no Google Cloud (e opcionalmente a região, padrão `us-central1`):
   ```bash
   gcloud auth application-default login
   export GOOGLE_CLOUD_PROJECT="seu-project-id-gcp"
   ```
   *(PowerShell: `$env:GOOGLE_CLOUD_PROJECT="seu-project-id-gcp"`)*

   Alternativamente, caso prefira usar uma chave da Gemini Developer API em vez da Vertex AI, defina `GEMINI_API_KEY`:
   ```bash
   export GEMINI_API_KEY="sua-chave-api"
   ```

4. **Execute o agente:**
   Estando na raiz do projeto `tar-agent/`, execute:
   ```bash
   python -m app.main
   ```

O script vai ler os arquivos, gerar a rede com a API do Gemini e salvar o arquivo `mapa_ator_rede.html` no diretório atual. Abra o HTML em um navegador para explorar e interagir com as conexões (física de gravidade).

## Licença

Este projeto está licenciado sob a [Licença MIT](LICENSE).
