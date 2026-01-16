import sys
import os
import argparse
from pathlib import Path

# Ensure mini_erp_ai can be imported if running directly
sys.path.append(str(Path(__file__).resolve().parent.parent))

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

from mini_erp_ai.analyzer.analyzer import CodebaseAnalyzer
from mini_erp_ai.rag.chunker import SemanticChunker
from mini_erp_ai.rag.vector_store import VectorStore
from mini_erp_ai.rag.rag_query import RAGQueryEngine
from mini_erp_ai.config import BASE_DIR

console = Console()

def run_analysis(target_dir):
    console.print(f"[bold green]Starting Analysis on {target_dir}...[/bold green]")
    
    # 1. AST Analysis
    analyzer = CodebaseAnalyzer(target_dir)
    analyzer.analyze()
    console.print("[green]AST Analysis complete. JSONs generated.[/green]")
    
    # 2. Chunking
    chunker = SemanticChunker()
    chunker.load_data()
    chunks = chunker.create_chunks()
    console.print(f"[green]Created {len(chunks)} chunks.[/green]")
    
    # 3. Vector Embedding
    if chunks:
        store = VectorStore()
        store.create_index(chunks)
        console.print("[green]Vector Index created and saved.[/green]")
    else:
        console.print("[yellow]No chunks found. Skipping vector indexing.[/yellow]")

def interactive_chat():
    console.print(Panel.fit("Welcome to Mini ERP AI Assistant", style="bold blue"))
    engine = RAGQueryEngine()
    
    while True:
        try:
            question = console.input("\n[bold cyan]You:[/bold cyan] ")
            if question.lower() in ["exit", "quit"]:
                break
            
            with console.status("[bold yellow]Thinking...[/bold yellow]"):
                answer = engine.query(question)
            
            console.print("\n[bold purple]AI Assistant:[/bold purple]")
            console.print(Markdown(answer))
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")

def main():
    parser = argparse.ArgumentParser(description="Mini ERP AI Code Intelligence")
    parser.add_argument("--analyze", help="Path to codebase to analyze", type=str)
    parser.add_argument("--ask", help="Ask a specific question", type=str)
    
    args = parser.parse_args()
    
    if args.analyze:
        run_analysis(args.analyze)
    elif args.ask:
        engine = RAGQueryEngine()
        answer = engine.query(args.ask)
        console.print(Markdown(answer))
    else:
        interactive_chat()

if __name__ == "__main__":
    main()
