# Divisão de endereço (Abril)

Método pandas + regex para dividir um campo de endereço em colunas
separadas, tratando múltiplos delimitadores (vírgula, hífen, barra)
em uma única chamada de `str.split`.

## Uso
```python
import pandas as pd
from dividir_endereco import dividir_endereco

df = pd.DataFrame({"endereco": ["Rua Tal, 123 - Centro - Rio de Janeiro/RJ"]})
df = dividir_endereco(df, "endereco")
```
