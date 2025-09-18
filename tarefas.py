import json
import os
from email_utils import enviar_email_sendgrid

TAREFAS_ARQUIVO = "tarefas.json"

def carregar_tarefas():
    if os.path.exists(TAREFAS_ARQUIVO):
        with open(TAREFAS_ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_tarefas(tarefas):
    with open(TAREFAS_ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)

def listar_tarefas(tarefas):
    if not tarefas:
        print("Nenhuma tarefa encontrada.")
    else:
        for i, tarefa in enumerate(tarefas, 1):
            print(f"{i}. {tarefa}")

def adicionar_tarefa(tarefas):
    tarefa = input("Digite a nova tarefa: ").strip()
    if tarefa:
        tarefas.append(tarefa)
        salvar_tarefas(tarefas)
        print("Tarefa adicionada.")
        enviar_email_sendgrid(
            assunto="Nova tarefa adicionada",
            conteudo=f"A seguinte tarefa foi adicionada: {tarefa}"
        )
    else:
        print("Tarefa vazia não adicionada.")

def remover_tarefa(tarefas):
    listar_tarefas(tarefas)
    try:
        idx = int(input("Digite o número da tarefa para remover: "))
        if 1 <= idx <= len(tarefas):
            removida = tarefas.pop(idx - 1)
            salvar_tarefas(tarefas)
            print(f"Tarefa '{removida}' removida.")
        else:
            print("Número inválido.")
    except ValueError:
        print("Entrada inválida.")
