"""
Divisão de campo de endereço em colunas com regex + split(expand=True).

Trata múltiplos delimitadores (vírgula, hífen, barra) em uma única chamada,
gerando colunas dinamicamente de acordo com o número de partes encontradas.
"""
import pandas as pd


def dividir_endereco(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """
    Divide `coluna` (ex.: "Rua Tal, 123 - Bairro - Cidade/UF") em colunas
    `coluna_parte_1`, `coluna_parte_2`, ... usando regex como delimitador.

    Exemplo:
        df = dividir_endereco(df, 'endereco')
    """
    partes = df[coluna].astype(str).str.split(r'\s*[-,/]\s*', regex=True, expand=True)
    partes.columns = [f'{coluna}_parte_{i + 1}' for i in range(partes.shape[1])]
    return pd.concat([df, partes], axis=1)


if __name__ == "__main__":
    df = pd.DataFrame({"endereco": ["Rua Tal, 123 - Centro - Rio de Janeiro/RJ"]})
    print(dividir_endereco(df, "endereco"))
