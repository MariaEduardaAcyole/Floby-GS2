# Floby - Automação de tarefas por fluxo

## 1. Descrição do Projeto

O **Floby** é uma plataforma de automação que permite que qualquer colaborador crie automações sem precisar programar. O usuário define um fluxo de tarefas repetitivas do seu dia a dia e o sistema interpreta essas tarefas, transformando-as em ações automatizadas na tela.

O protótipo em Python inclui:
- Criação de fluxos com tarefas personalizadas.
- Execução simulada das tarefas usando **PyAutoGUI**
**Fluxo teste:** Enviar emails (abrir programas, digitar textos)

- Salvamento e carregamento de fluxos em arquivo JSON, formando uma biblioteca pessoal de automações.
- Interface em terminal simples e intuitiva.

O objetivo é demonstrar como a automação pode aumentar a produtividade, reduzir tarefas repetitivas e capacitar colaboradores a criar automações de forma independente.

---

# 👥 Integrantes do Grupo

| Nome                          | RM     |
| ----------------------------- | ------ |
| Maria Eduarda S. Acyole de O. | 566337 |
| Gabriela Tavares              | 562291 |
| Matheus Goes                  | 566407 |

---


## 2. Funcionalidades do Protótipo

1. **Criar Fluxo**: Permite criar um fluxo de tarefas e salvá-lo.
2. **Listar Fluxos**: Exibe todos os fluxos salvos.
3. **Executar Fluxo**: Executa o fluxo escolhido simulando ações na tela.
4. **Sair**: Encerra o programa.

**Exemplos de tarefas simuladas:**
- Abrir o Google Chrome.
- Abrir Gmail e criar um novo e-mail.

---

## 3. Requisitos do Sistema

- Python 3.x
- Sistema operacional Windows (recomendado para simulação com PyAutoGUI)
- Conexão com a internet (opcional, para abrir Gmail ou navegador)

---

## 4. Dependências

#### 1. O projeto depende de pacotes Python que podem ser instalados via **pip**:

```bash
pip install pyautogui
```

#### 2. Dependência de Configuração (IMPORTANTE para o teste de envio de e-mail)

Para que a funcionalidade “Novo e-mail” funcione durante a automação, é necessário ativar os atalhos de teclado do Gmail.
Isso ocorre porque o protótipo utiliza o atalho C (atalho oficial do Gmail para compor um e-mail) através do comando:

```pyautogui.press("c")```

Sem essa ativação, o Gmail não abrirá a janela de criação de e-mail, impedindo o fluxo de funcionar.

#### ✔ Como ativar os atalhos no Gmail:

1. Acessar o Gmail: https://mail.google.com
2. Clicar no ícone ⚙️ Configurações (canto superior direito). 
3. Selecionar Ver todas as configurações. 
4. Na aba Geral, localizar a opção Atalhos de teclado. 
5. Selecionar: Atalhos de teclado ativados. 
6. Rolar até o final da página e clicar em Salvar alterações.

Após isso, o atalho C funcionará em qualquer lugar do Gmail e a automação executará corretamente o fluxo “Enviar e-mail”.

## 5. Observações

- As tarefas simuladas dependem de programas instalados no computador, como Google Chrome, Gmail, Calculadora e Bloco de Notas.
- Para fluxos mais complexos, é possível adicionar novas funções de simulação.
- O projeto demonstra conceitos essenciais de Python, incluindo:
    - Variáveis, listas e dicionários.
    - Estruturas de controle (if, for, while).
    - Funções com parâmetros e modularidade.
    - Manipulação de arquivos (leitura/escrita JSON).
    - Tratamento de exceções.
    - Automação de tarefas com PyAutoGUI.

