
import unittest
import tarefas
import io
from contextlib import redirect_stdout

class TestCasosExtremos(unittest.TestCase):
    def test_adicionar_tarefa_vazia(self):
        lista = []
        tarefas.input = lambda _: "   "
        f = io.StringIO()
        with redirect_stdout(f):
            tarefas.adicionar_tarefa(lista)
        saida = f.getvalue()
        self.assertIn("Tarefa vazia não adicionada.", saida)
        self.assertEqual(lista, [])

    def test_remover_tarefa_inexistente(self):
        lista = ["Tarefa 1"]
        tarefas.input = lambda _: "5"
        f = io.StringIO()
        with redirect_stdout(f):
            tarefas.remover_tarefa(lista)
        saida = f.getvalue()
        self.assertIn("Número inválido.", saida)
        self.assertEqual(lista, ["Tarefa 1"])

    def test_listar_tarefas_vazia(self):
        lista = []
        f = io.StringIO()
        with redirect_stdout(f):
            tarefas.listar_tarefas(lista)
        saida = f.getvalue()
        self.assertIn("Nenhuma tarefa encontrada.", saida)

if __name__ == "__main__":
    unittest.main()
