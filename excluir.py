from psycopg2 import Error
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from conexao import abrir_conexao
from listar import mostrar_apostas

console = Console()

def remover_aposta():
    console.print(Panel("[bold green]Excluir Aposta[/]"))
    mostrar_apostas()

    id_aposta = Prompt.ask("Digite o ID da aposta que deseja excluir")

    conexao = abrir_conexao()
    cursor = conexao.cursor()
    try:
        cursor.execute("SELECT nome, selecao FROM apostas WHERE id = %s", (id_aposta,))
        aposta = cursor.fetchone()

        if not aposta:
            console.print("[bold yellow]Aposta não encontrada.[/]")
            return

        confirmar = Prompt.ask(
            f"Confirmar exclusão da aposta de [bold white]{aposta[0]}[/] na seleção [bold white]{aposta[1]}[/]?",
            choices=["s", "n"]
        )

        if confirmar == "s":
            cursor.execute("DELETE FROM apostas WHERE id = %s", (id_aposta,))
            conexao.commit()
            console.print("[bold green]Aposta excluída com sucesso! :heavy_check_mark:[/]")
        else:
            console.print("[blue]Exclusão cancelada.[/]")
    except Error as erro:
        console.print(f"[bold white]Erro ao excluir: {erro}[/]")
        conexao.rollback()
    finally:
        cursor.close()
        conexao.close()
