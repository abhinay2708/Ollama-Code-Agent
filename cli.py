# cli.py
import click
from agent import create_agent

@click.group()
def cli():
    """CLI for Ollama Code Agent"""
    pass

@cli.command()
@click.option("--language", required=True, help="Programming language (e.g. python, javascript).")
@click.option("--task", required=True, help="Task description to generate code for.")
def write(language, task):
    agent = create_agent()
    response = agent(f"Write {language} code for the following task:\n{task}")
    click.echo(response)

@cli.command()
@click.option("--language", required=True, help="Programming language of the code.")
@click.option("--code", required=True, help="Code snippet to explain.")
def explain(language, code):
    agent = create_agent()
    response = agent(f"Explain this {language} code:\n{code}")
    click.echo(response)

if __name__ == "__main__":
    cli()
