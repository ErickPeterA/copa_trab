from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from conexao import preparar_banco
from incluir import cadastrar_aposta
from listar import mostrar_apostas
from alterar import editar_aposta
from excluir import remover_aposta
from simular import calcular_resultado

console = Console()

preparar_banco()

while True:
    console.print(Panel("[bold green]Apostas da Copa do Mundo 2026 :trophy:[/]"))
    console.print("[green][1][/green] Apostar")
    console.print("[yellow][2][/yellow] Listar apostas")
    console.print("[blue][3][/blue] Alterar aposta")
    console.print("[white][4] Excluir aposta[/]")
    console.print("[green][5][/green] Simular resultado")
    console.print("[yellow][0][/yellow] Sair")

    opcao = Prompt.ask("\nEscolha uma opção")

    if opcao == "1":
        cadastrar_aposta()
    elif opcao == "2":
        mostrar_apostas()
    elif opcao == "3":
        editar_aposta()
    elif opcao == "4":
        remover_aposta()
    elif opcao == "5":
        calcular_resultado()
    elif opcao == "0":
        console.print("[bold yellow]Saindo... até mais! :wave:[/]")
        break
