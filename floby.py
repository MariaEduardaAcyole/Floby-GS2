# ----------------------------------------------------------
# Projeto: Floby - Automação de tarefas por fluxogramas
# Aluno(a)s:
#   - Maria Eduarda S. Acyole de O. 566337
#   - Gabriela Tavares 562291
#   - Matheus Goes 566407
# Para testar a automação use a opção Enviar email
# ----------------------------------------------------------

import json
import os
import time
import pyautogui

# ---------------- Dados Globais ---------------- #
fluxos = {}  # Dicionário para armazenar fluxos do usuário

# MANIPULAÇÃO DE ARQUIVOS

def salvar_fluxo(fluxo_nome, tarefas):
    """Salva o fluxo de tarefas em arquivo JSON."""
    try:
        fluxos[fluxo_nome] = tarefas
        with open("fluxos.json", "w") as arquivo:
            json.dump(fluxos, arquivo, indent=4)
        print(f"Fluxo '{fluxo_nome}' salvo com sucesso!")
    except Exception as e:
        print(f"Erro ao salvar fluxo: {e}")


def carregar_fluxos():
    """Carrega fluxos do arquivo JSON, se existir."""
    global fluxos
    if os.path.exists("fluxos.json"):
        try:
            with open("fluxos.json", "r") as arquivo:
                fluxos = json.load(arquivo)
        except Exception as e:
            print(f"Erro ao carregar fluxos: {e}")

# GERENCIAMENTO DE FLUXOS

def criar_fluxo():
    """Cria um novo fluxo preenchido pelo usuário."""
    fluxo_nome = input("Digite o nome do fluxo: ")
    tarefas = []

    print(
        "\nDigite suas tarefas. Exemplos: 'Abrir o Google', 'Digitar texto', 'Abrir Gmail', 'Novo email'\n"
    )

    while True:
        tarefa = input("Digite uma tarefa ou 'sair' para finalizar: ")
        if tarefa.lower() == 'sair':
            break
        tarefas.append(tarefa)

    salvar_fluxo(fluxo_nome, tarefas)


def listar_fluxos():
    """Lista os fluxos salvos."""
    if not fluxos:
        print("Nenhum fluxo salvo.")
        return
    print("\nFluxos salvos:")
    for nome in fluxos:
        print(f"- {nome}")

# EXECUÇÃO DE FLUXOS

def executar_fluxo():
    """
    Executa um fluxo tarefa por tarefa.
    A próxima tarefa só inicia se a anterior terminar com sucesso.
    """
    listar_fluxos()
    escolha = input("\nDigite o nome do fluxo que deseja executar: ")

    if escolha not in fluxos:
        print("Fluxo não encontrado!")
        return

    print(f"\nExecutando fluxo '{escolha}'...")

    for i, tarefa in enumerate(fluxos[escolha], start=1):
        print(f"\nTarefa {i}: {tarefa}")

        # Executa a tarefa e checa se funcionou
        terminou = simular_tarefa(tarefa)

        if terminou:
            print(f"Tarefa {i} concluída! ✓")
        else:
            print(f"⚠ Erro: A tarefa '{tarefa}' falhou. Interrompendo execução do fluxo.")
            break  # Para tudo

        time.sleep(1)  # Pausa entre tarefas


# SIMULAÇÃO DAS TAREFAS (PyAutoGUI)

def simular_tarefa(tarefa):
    """
    Simula tarefas usando funções auxiliares.
    Retorna True se concluiu, False se houve falha.
    """
    try:
        tarefa_lower = tarefa.lower()

        if tarefa_lower == "abrir o google":
            return abrir_programa("chrome")

        elif tarefa_lower == "abrir gmail":
            return abrir_gmail()

        elif tarefa_lower == "novo email":
            return digitar_email("Bem vindo(a) ao Floby!")

        else:
            print(f"Tarefa '{tarefa}' não possui simulação automática.")
            return True  # Continua o fluxo normalmente

    except Exception as e:
        print(f"Erro ao executar tarefa '{tarefa}': {e}")
        return False


# FUNÇÕES AUXILIARES DE AÇÃO

def abrir_programa(nome_programa):
    """Abre um programa usando o menu iniciar."""
    try:
        pyautogui.press('win')
        time.sleep(0.5)
        pyautogui.write(nome_programa)
        pyautogui.press('enter')
        time.sleep(3)
        return True
    except:
        return False


def abrir_gmail():
    """Abre o Gmail no navegador."""
    try:
        time.sleep(1)
        pyautogui.write("https://mail.google.com/")
        pyautogui.press('enter')
        time.sleep(6)
        return True
    except:
        return False


def digitar_email():
    """Simula criação e digitação de um e-mail."""
    try:
        pyautogui.press('c')  # Novo email
        time.sleep(5)
        pyautogui.press("tab")
        time.sleep(1)
        pyautogui.write("Bem vindo ao Floby")
        return True
    except:
        return False

# MAIN MENU

def main():
    carregar_fluxos()

    while True:
        print("\n--- Floby - Automação Simulada ---")
        print("1. Criar fluxo")
        print("2. Listar fluxos")
        print("3. Executar fluxo")
        print("4. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            criar_fluxo()
        elif opcao == '2':
            listar_fluxos()
        elif opcao == '3':
            executar_fluxo()
        elif opcao == '4':
            print("Encerrando Floby...")
            break
        else:
            print("Opção inválida! Tente novamente.")


# EXECUTAR PROGRAMA

if __name__ == "__main__":
    main()
