"""
merge_pdfs.py
-------------
Script simples para unir arquivos PDF em um único PDF.

Uso:
    python merge_pdfs.py arquivo1.pdf arquivo2.pdf saida.pdf

Se os argumentos não forem informados, o script entra em modo interativo.
"""

import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def merge_pdfs(pdf1: str, pdf2: str, output: str) -> None:
    """
    Une dois arquivos PDF em um único arquivo.

    Args:
        pdf1: Caminho do primeiro PDF.
        pdf2: Caminho do segundo PDF.
        output: Caminho do arquivo PDF de saída.
    """
    writer = PdfWriter()

    for pdf_path in (pdf1, pdf2):
        path = Path(pdf_path)

        if not path.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {pdf_path}")

        if path.suffix.lower() != ".pdf":
            raise ValueError(f"Arquivo inválido (não é PDF): {pdf_path}")

        reader = PdfReader(path)

        for page in reader.pages:
            writer.add_page(page)

    output_path = Path(output)

    with output_path.open("wb") as file:
        writer.write(file)

    print(f"PDF gerado com sucesso: {output_path}")


def main() -> None:
    """
    Ponto de entrada do script.
    """
    if len(sys.argv) == 4:
        pdf1, pdf2, output = sys.argv[1:4]
    else:
        print("Modo interativo\n")

        pdf1 = input("Primeiro PDF: ").strip()
        pdf2 = input("Segundo PDF: ").strip()
        output = (
            input("Arquivo de saída [merged.pdf]: ").strip()
            or "merged.pdf"
        )

    try:
        merge_pdfs(pdf1, pdf2, output)

    except Exception as error:
        print(f"Erro: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
