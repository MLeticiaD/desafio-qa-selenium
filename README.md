# Desafio Técnico — Automação de Testes com Selenium

Projeto desenvolvido como parte do desafio técnico para a vaga de **Analista de QA Júnior**.

O objetivo é automatizar cenários de teste do **Swag Labs**, um e-commerce de demonstração disponibilizado pela Sauce Labs para práticas de testes e automação.

Os testes foram desenvolvidos utilizando **Python**, **Selenium WebDriver** e **pytest**.

## Sumário

* [Tecnologias utilizadas](#tecnologias-utilizadas)
* [Pré-requisitos](#pré-requisitos)
* [Instalação](#instalação)
* [Executando os testes](#executando-os-testes)
* [Estrutura do projeto](#estrutura-do-projeto)
* [Cenários automatizados](#cenários-automatizados)
* [Decisões tomadas](#decisões-tomadas)
* [Limitações conhecidas](#limitações-conhecidas)
* [Melhorias futuras](#melhorias-futuras)
* [Resultado esperado](#resultado-esperado)
* [Observações finais](#observações-finais)

## Tecnologias utilizadas

* Python 3.11
* Selenium 4
* pytest
* Google Chrome
* Visual Studio Code

## Pré-requisitos

Antes de executar o projeto, é necessário possuir:

* Python 3.10 ou superior;
* Google Chrome instalado;
* Git, caso o projeto seja clonado de um repositório;
* Terminal, PowerShell ou terminal integrado do VS Code.

Para verificar a versão instalada do Python:

```bash
python --version
```

O projeto foi desenvolvido utilizando Python 3.11.

> **Nota:** não é necessário baixar o ChromeDriver manualmente. A partir da versão 4, o Selenium inclui o **Selenium Manager**, que identifica a versão do Chrome instalada e baixa o driver compatível automaticamente.

## Instalação

### 1. Obter o projeto

Caso esteja utilizando um repositório Git:

```bash
git clone <URL_DO_REPOSITORIO>
```

Depois, acesse a pasta:

```bash
cd selenium_testes
```

Caso o projeto tenha sido recebido como arquivo `.zip`, basta extrair o conteúdo e abrir a pasta do projeto no terminal ou VS Code.

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

O ambiente virtual permite manter as dependências deste projeto isoladas das demais instalações Python do computador.

### 3. Ativar o ambiente virtual

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

Após a ativação, o terminal deverá apresentar algo semelhante a:

```text
(.venv) PS C:\...\selenium_testes>
```

Caso o PowerShell bloqueie a execução do script por causa da política de execução, é possível liberar scripts apenas para a sessão atual:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Em seguida:

```powershell
.\.venv\Scripts\Activate.ps1
```

Essa alteração é válida somente para o processo atual do PowerShell.

### 4. Instalar as dependências

Com o ambiente virtual ativado:

```bash
pip install -r requirements.txt
```

As principais dependências utilizadas são:

* `selenium`
* `pytest`

## Executando os testes

### Executar toda a suíte

Na raiz do projeto:

```bash
pytest -s
```

O pytest localizará automaticamente os arquivos e funções de teste.

### Executar somente os testes de login

```bash
pytest -s tests/test_login.py
```

### Executar somente o teste do carrinho

```bash
pytest -s tests/test_carrinho.py
```

### Executar somente o teste de checkout

```bash
pytest -s tests/test_checkout.py
```

### Executar um teste específico

Também é possível executar apenas uma função utilizando `::`.

Exemplo:

```bash
pytest -s tests/test_login.py::test_login_com_senha_invalida
```

## Estrutura do projeto

```text
selenium_testes/
│
├── tests/
│   ├── test_login.py
│   ├── test_carrinho.py
│   └── test_checkout.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

### `tests/test_login.py`

Contém os cenários relacionados à autenticação:

* login realizado com sucesso;
* tentativa de login com senha inválida;
* tentativa de login com usuário bloqueado.

### `tests/test_carrinho.py`

Contém o cenário responsável por adicionar um produto ao carrinho e validar a atualização do contador.

### `tests/test_checkout.py`

Contém o fluxo de compra ponta a ponta, desde o login até a confirmação do pedido.

### `requirements.txt`

Contém as dependências necessárias para executar o projeto.

### `.gitignore`

Impede que arquivos e diretórios locais ou gerados automaticamente sejam adicionados ao repositório, incluindo:

```text
.venv/
__pycache__/
.pytest_cache/
*.pyc
.vscode/
```

## Cenários automatizados

### Cenário 1 — Login com sucesso

Realiza login utilizando o usuário `standard_user` e verifica se a página de produtos foi carregada corretamente.

A validação é realizada verificando se o título apresentado após o login é:

```text
Products
```

### Cenário 2 — Login com senha inválida

Tenta realizar login com `standard_user` utilizando uma senha inválida.

O teste verifica:

* se a mensagem de erro esperada é exibida;
* se o usuário permanece na tela de login e não é autenticado.

### Cenário 3 — Usuário bloqueado

Tenta realizar login utilizando:

```text
locked_out_user
```

O teste verifica se o sistema apresenta a mensagem específica informando que o usuário está bloqueado.

### Cenário 4 — Adicionar produto ao carrinho

Realiza login com um usuário válido e adiciona o produto **Sauce Labs Backpack** ao carrinho.

Após a inclusão, verifica se o contador exibido no ícone do carrinho foi atualizado para:

```text
1
```

### Cenário 5 — Compra completa

Executa um fluxo de compra ponta a ponta:

1. realiza login;
2. adiciona o Sauce Labs Backpack ao carrinho;
3. abre o carrinho;
4. inicia o checkout;
5. preenche os dados obrigatórios;
6. avança para a visão geral do pedido;
7. finaliza a compra;
8. verifica a confirmação do pedido.

Ao final, o teste valida a mensagem:

```text
Thank you for your order!
```

## Decisões tomadas

### pytest

Foi escolhido o `pytest` pela simplicidade para criação e execução dos testes.

A convenção `test_` foi utilizada nos nomes dos arquivos e funções para permitir que os testes sejam descobertos automaticamente pelo pytest.

### Esperas explícitas

Foi utilizado `WebDriverWait` em conjunto com `expected_conditions`.

Exemplo:

```python
campo_usuario = wait.until(
    EC.visibility_of_element_located((By.ID, "user-name"))
)
```

Essa abordagem foi escolhida em vez de `time.sleep()` para evitar esperas fixas.

Com uma espera explícita, o Selenium aguarda somente até que a condição necessária seja atendida, dentro de um limite configurado. Isso ajuda a tornar os testes mais rápidos e menos suscetíveis a variações no tempo de carregamento da aplicação.

Também foram utilizadas condições diferentes de acordo com a ação esperada, como:

```python
EC.visibility_of_element_located(...)
```

para elementos que precisam estar visíveis e:

```python
EC.element_to_be_clickable(...)
```

para elementos que precisam estar disponíveis para clique.

### Seletores

Foram utilizados seletores simples e legíveis, principalmente:

* `By.ID`;
* `By.CLASS_NAME`;
* `By.CSS_SELECTOR`.

Quando disponível, também foi utilizado o atributo `data-test`, por ser apropriado para identificar elementos durante a automação.

### Testes independentes

Cada cenário prepara seu próprio estado e pode ser executado individualmente.

Por exemplo, um teste que necessita de autenticação realiza seu próprio login em vez de depender da execução de outro teste anterior.

Essa decisão evita dependência entre os casos de teste e permite executar qualquer cenário isoladamente.

### Asserts com mensagens claras

Os testes possuem asserts com mensagens que procuram indicar claramente o comportamento que não correspondeu ao esperado.

Exemplo:

```python
assert titulo.text == "Products", (
    "A página de produtos não foi carregada após o login."
)
```

Dessa forma, quando uma validação falha, o resultado do teste fornece uma indicação do problema encontrado.

### Organização dos testes

Os cenários foram separados de acordo com a funcionalidade:

* autenticação em `test_login.py`;
* carrinho em `test_carrinho.py`;
* fluxo de compra em `test_checkout.py`.

A intenção foi manter uma estrutura simples e fácil de compreender, adequada ao tamanho atual da suíte.

## Limitações conhecidas

A implementação atual foi mantida propositalmente simples e focada nos cinco cenários obrigatórios do desafio.

Algumas limitações atuais são:

* existe repetição do fluxo de login entre diferentes testes;
* o gerenciamento do WebDriver ainda é realizado diretamente em cada cenário;
* os seletores estão definidos diretamente nos arquivos de teste;
* os testes executam com a interface gráfica do navegador;
* não há captura automática de screenshot em caso de falha;
* não há pipeline de integração contínua configurado.

Essas limitações não impedem a execução dos cenários atuais, mas seriam pontos de evolução caso a suíte aumentasse.

## Melhorias futuras

Com mais tempo, algumas melhorias que poderiam ser implementadas seriam:

### Fixtures do pytest

Criar fixtures para centralizar a inicialização e encerramento do WebDriver, reduzindo repetição entre os testes.

Também seria possível criar uma preparação reutilizável para cenários que necessitam de autenticação.

### Page Object Model

Separar os elementos e ações das páginas utilizando **Page Object Model (POM)**.

Isso permitiria retirar seletores e ações repetidas dos arquivos de teste e centralizá-los em classes responsáveis por cada página.

Uma possível estrutura futura seria:

```text
selenium_testes/
├── pages/
│   ├── login_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_carrinho.py
│   └── test_checkout.py
│
├── conftest.py
├── requirements.txt
└── README.md
```

### Parametrização

Utilizar `pytest.mark.parametrize` em cenários semelhantes de autenticação, permitindo testar diferentes combinações de usuário e senha com menor repetição de código.

### Screenshots em falhas

Adicionar captura automática de screenshot quando um teste falhar, facilitando a análise do estado da aplicação no momento do problema.

### Execução headless

Adicionar uma configuração opcional para executar o Chrome em modo `headless`, permitindo rodar os testes sem abrir visualmente o navegador.

### Integração contínua

Configurar uma pipeline, por exemplo com GitHub Actions, para executar automaticamente a suíte de testes a cada alteração enviada ao repositório.

## Resultado esperado

Após executar:

```bash
pytest -s
```

a suíte deve identificar e executar os cinco cenários automatizados.

Uma execução bem-sucedida deverá terminar indicando:

```text
5 passed
```

## Observações finais

A implementação priorizou testes simples, independentes e com validações explícitas.

O foco foi cobrir os cinco cenários solicitados utilizando esperas explícitas do Selenium e mantendo o código legível, evitando adicionar abstrações ou diferenciais sem necessidade para o tamanho atual do projeto.